import datetime as dt, json, tempfile, unittest
from pathlib import Path
from zoneinfo import ZoneInfo
from worker_schedule import run_due,validate,due
class ScheduleTests(unittest.TestCase):
    def test_separate_slots_and_catchup(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/"state").mkdir()
            cfg={"enabled":True,"timezone":"America/New_York","tasks":[{"id":"daily","kind":"review-queue","day":"daily","at":"08:00"},{"id":"weekly","kind":"recap","day":"monday","at":"08:15"}]}
            (root/"state"/"schedule.json").write_text(json.dumps(cfg))
            now=dt.datetime(2026,12,23,9,tzinfo=ZoneInfo("America/New_York"))
            first=run_due(root,now,lambda *a:{"tested":True})
            self.assertEqual(len(first["receipts"]),2)
            self.assertEqual(first["receipts"][1]["slot"][:10],"2026-12-21")
            self.assertEqual(run_due(root,now,lambda *a:{"tested":True})["receipts"],[])
            later=run_due(root,now+dt.timedelta(days=3),lambda *a:{"tested":True})
            self.assertEqual([x["task"] for x in later["receipts"]],["daily"])
    def test_no_creation_or_shell(self):
        for kind in ("shell","clone","create-worker","exec"):
            with self.assertRaises(ValueError):validate({"enabled":True,"timezone":"UTC","tasks":[{"id":"bad","kind":kind,"at":"08:00","day":"daily"}]})
    def test_no_traversal(self):
        with self.assertRaises(ValueError):validate({"enabled":True,"timezone":"UTC","sources":[{"source":"X","file":"../secret.json"}]})
    def test_disabled(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertFalse(run_due(Path(d))["enabled"])
if __name__=="__main__":unittest.main()
