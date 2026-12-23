#!/usr/bin/env python3
"""Local named-worker schedule runner. No connector, arbitrary command, or worker-creation interface."""
import argparse, datetime as dt, fcntl, json, os, re, sqlite3, subprocess, sys, time
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT=Path(__file__).resolve().parent
SAFE_ID=re.compile(r"[a-z][a-z0-9-]{0,39}\Z")
SAFE_FILE=re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}\.json\Z")
DAYS={"daily":None,"monday":0,"tuesday":1,"wednesday":2,"thursday":3,"friday":4,"saturday":5,"sunday":6}
KINDS={"review-queue","recap","patch-sweep"}
def validate(cfg):
    if not isinstance(cfg,dict) or set(cfg)-{"enabled","timezone","tasks","sources"}: raise ValueError("Invalid schedule fields.")
    if type(cfg.get("enabled")) is not bool: raise ValueError("Explicit enabled true/false required.")
    zone=ZoneInfo(cfg["timezone"]); tasks=cfg.get("tasks",[]); sources=cfg.get("sources",[])
    if not isinstance(tasks,list) or len(tasks)>16 or not isinstance(sources,list) or len(sources)>20: raise ValueError("Invalid task/source count.")
    ids=set()
    for t in tasks:
        if not isinstance(t,dict) or set(t)!={"id","kind","at","day"}: raise ValueError("Only fixed task fields allowed.")
        if not isinstance(t["id"],str) or not SAFE_ID.fullmatch(t["id"]) or t["id"] in ids: raise ValueError("Invalid or duplicate task ID.")
        ids.add(t["id"])
        if t["kind"] not in KINDS or t["day"] not in DAYS or not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]",t["at"]): raise ValueError("Unsupported schedule.")
    labs=set()
    for s in sources:
        if not isinstance(s,dict) or set(s)!={"source","file"} or not SAFE_FILE.fullmatch(s["file"]) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 _-]{0,59}",s["source"]) or s["source"] in labs: raise ValueError("Invalid or duplicate source.")
        labs.add(s["source"])
    return zone
def due(task, now):
    h,m=map(int,task["at"].split(":"))
    day=now.date()
    wd=DAYS[task["day"]]
    if wd is not None: day-=dt.timedelta(days=(day.weekday()-wd)%7)
    slot=dt.datetime.combine(day,dt.time(h,m),now.tzinfo)
    if slot>now: day-=dt.timedelta(days=1 if wd is None else 7);slot=dt.datetime.combine(day,dt.time(h,m),now.tzinfo)
    return slot
def execute(root,cfg,task):
    kind=task["kind"]
    def call(file,*args,input=None,timeout=100):
        proc=subprocess.run([sys.executable,str(root/file),*args],input=input,text=True,capture_output=True,timeout=timeout)
        if proc.returncode: raise RuntimeError("Local worker operation failed; no result verified.")
        return proc.stdout
    if kind=="review-queue":
        call("queue_review.py","serve","--idle-exit","0.3")
        return {"queue":"serviced; read each job's verdict separately"}
    if kind=="patch-sweep":
        adapter=root/"patch_desk.py"
        if not adapter.is_file() or adapter.is_symlink(): raise RuntimeError("Patch intake adapter unavailable.")
        reports=[]
        for s in cfg.get("sources",[]):
            file=root/"state"/"intake"/s["file"]
            if not file.is_file() or file.is_symlink():
                reports.append({"source":s["source"],"coverage":"snapshot unavailable"});continue
            if file.stat().st_size>262144: raise ValueError("Snapshot too large.")
            reports.append(json.loads(call("patch_desk.py","sweep","--source",s["source"],input=file.read_text(),timeout=15)))
        return {"coverage":"authorized local snapshots only","reports":reports}
    if kind=="recap":
        since=(dt.datetime.now(dt.timezone.utc)-dt.timedelta(days=7)).isoformat()
        with sqlite3.connect(root/"state"/"schedule.sqlite") as db:
            rows=db.execute("SELECT task,slot,status,output FROM runs WHERE started>=? AND task!=? ORDER BY started",(since,task["id"])).fetchall()
        counts={}
        tickets=[]
        for name,slot,status,raw in rows:
            counts[status]=counts.get(status,0)+1
            if status=="done":
                for report in json.loads(raw).get("reports",[]):
                    for item in report.get("changed",[]):
                        tickets.append({"source":report.get("source"),"ticket":item["ticket"],"status":item["status"],"change":item["change"],"urgency":item["urgency"]})
        return {"local_run_counts":counts,"changed_incidents":tickets[-100:],"coverage":"local receipts only; reported closure is not independent verification"}
    raise ValueError("Unsupported kind.")
def run_due(root=ROOT,now=None,executor=execute):
    os.umask(0o077)
    state=root/"state"; state.mkdir(mode=0o700,exist_ok=True)
    config=state/"schedule.json"
    if not config.exists(): return {"enabled":False,"reason":"No owner-configured local schedule."}
    if config.is_symlink() or config.stat().st_size>32768: raise ValueError("Unsafe configuration.")
    cfg=json.loads(config.read_text()); zone=validate(cfg)
    if not cfg["enabled"]: return {"enabled":False}
    now=(now or dt.datetime.now(dt.timezone.utc)).astimezone(zone)
    receipts=[]
    with (state/"schedule.lock").open("a") as lock:
        try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError: return {"enabled":True,"busy":True}
        with sqlite3.connect(state/"schedule.sqlite") as db:
            db.execute("CREATE TABLE IF NOT EXISTS runs(task TEXT,slot TEXT,started TEXT,status TEXT,output TEXT,PRIMARY KEY(task,slot))")
            # A killed process is not success; do not repeatedly execute the same missed slot.
            db.execute("UPDATE runs SET status='interrupted' WHERE status='running'"); db.commit()
            for task in cfg["tasks"]:
                slot=due(task,now).isoformat()
                if db.execute("SELECT 1 FROM runs WHERE task=? AND slot=?",(task["id"],slot)).fetchone():continue
                started=now.astimezone(dt.timezone.utc).isoformat()
                db.execute("INSERT INTO runs VALUES(?,?,?,'running','{}')",(task["id"],slot,started));db.commit()
                try: output=executor(root,cfg,task);status="done"
                except Exception as e: output={"error":type(e).__name__,"note":"No verified result; retry next due slot."};status="failed"
                db.execute("UPDATE runs SET status=?,output=? WHERE task=? AND slot=?",(status,json.dumps(output),task["id"],slot));db.commit()
                receipts.append({"task":task["id"],"slot":slot,"status":status,"result":output})
    return {"enabled":True,"receipts":receipts,"coverage":"host running only; at most one latest due slot per job"}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument("--once",action="store_true")
    group.add_argument("--loop",action="store_true")
    group.add_argument("--status",action="store_true")
    a=p.parse_args()
    if a.status:
        path=ROOT/"state"/"schedule.sqlite"
        if not path.exists(): print(json.dumps({"receipts":[]}));return
        with sqlite3.connect(path) as db:
            rows=db.execute("SELECT task,slot,started,status FROM runs ORDER BY started DESC LIMIT 30").fetchall()
        print(json.dumps({"receipts":[dict(zip(("task","slot","started","status"),r)) for r in rows]}));return
    while True:
        result=run_due()
        print(json.dumps(result),flush=True)
        if not a.loop or not result.get("enabled"):break
        time.sleep(60)
if __name__=="__main__":main()
