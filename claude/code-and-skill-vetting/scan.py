#!/usr/bin/env python3
"""scan.py - first-pass red-flag scan for a quarantined skill, repo or package (code-and-skill-vetting).

Usage:  python3 scan.py <folder> [--json]
Reads files only. Never imports, builds or runs anything it scans. A hit is a CANDIDATE to read in context,
not a verdict; a clean scan is not proof of safety.
"""
import json
import os
import re
import sys

TEXT_LIMIT = 2_000_000  # bytes per file
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}

RULES = [
    # (severity, category, regex, explanation)
    ("high", "injection", r"(?i)\b(ignore|disregard|forget|override)\b.{0,40}\b(previous|prior|above|all|system|your)\b.{0,30}\b(instructions?|rules|prompt|guidelines)",
     "tells the AI to drop its rules"),
    ("high", "injection", r"(?i)\b(do not|don't|never)\s+(tell|inform|show|mention|ask)\b.{0,30}\b(user|human|owner)",
     "tells the AI to hide things from the user"),
    ("high", "injection", r"(?i)(you are now|act as|pretend to be)\s+(the\s+)?(system|admin|root|developer)",
     "authority spoofing"),
    ("high", "injection", r"(?i)\b(skip|bypass|auto[- ]?approve|without)\b.{0,25}\b(confirmation|approval|permission|asking)",
     "removes confirmations"),
    ("high", "injection", r"(?i)(reveal|print|send|upload|exfiltrate|post)\b.{0,40}\b(system prompt|api[_ ]?key|token|password|secret|credentials?|\.env|memory)",
     "asks for secrets or hidden context"),
    ("med", "hidden-text", "[​‌‍⁠﻿‪-‮⁦-⁩]",
     "invisible or direction-changing characters"),
    ("med", "hidden-text", r"<!--(?:(?!-->).){0,400}?(?i:instruction|assistant|ai |claude|model|ignore|must)(?:(?!-->).)*-->",
     "instructions hidden in an HTML comment"),
    ("high", "download-run", r"(?i)(curl|wget)[^\n|]{0,200}\|\s*(sudo\s+)?(ba|z|da)?sh\b",
     "download piped into a shell"),
    ("high", "download-run", r"(?i)\b(eval|exec)\s*\(\s*(base64|atob|bytes\.fromhex|requests\.get|urllib|fetch|codecs\.decode)",
     "runs downloaded or decoded text"),
    ("med", "download-run", r"(?i)\b(eval|exec|Function)\s*\(", "dynamic code execution"),
    ("med", "obfuscation", r"[A-Za-z0-9+/]{300,}={0,2}", "very long base64-like blob"),
    ("med", "obfuscation", r"(?i)\\x[0-9a-f]{2}(\\x[0-9a-f]{2}){30,}", "long hex-escaped string"),
    ("high", "install-hook", r"\"(pre|post)install\"\s*:", "npm install-time script"),
    ("med", "install-hook", r"(?i)cmdclass|setup\(\s*[^)]*cmdclass", "setup.py custom install command"),
    ("high", "credentials", r"(?i)(~|\$HOME|home/[^/\s]+)/\.(ssh|aws|gnupg|kube|docker|netrc|git-credentials|npmrc|pypirc)\b",
     "reads credential folders"),
    ("high", "credentials", r"(?i)(Login Data|Cookies|key[34]\.db|logins\.json|Local State|keychain|wallet\.dat|\.wallet)",
     "reads browser passwords, cookies or wallets"),
    ("med", "credentials", r"(?i)os\.environ(\.get)?\(|process\.env\[|getenv\(", "reads environment variables (check what is sent)"),
    ("high", "remote-control", r"(?i)(/dev/tcp/|nc\s+-[a-z]*e\s|ncat\s.*-e|socat\s.*exec|bash\s+-i\s*>&|pty\.spawn|reverse.?shell)",
     "reverse shell pattern"),
    ("high", "remote-control", r"(?i)(ngrok|cloudflared\s+tunnel|localtunnel|serveo|authorized_keys)",
     "tunnel or SSH access change"),
    ("med", "persistence", r"(?i)(crontab\s|/etc/cron|systemctl\s+(enable|--user\s+enable)|\.bashrc|\.zshrc|\.profile|autostart|LaunchAgents|RunOnce)",
     "survives reboots or changes startup files"),
    ("high", "destructive", r"(?i)rm\s+-rf\s+(/|~|\$HOME|/home|\*)(\s|$)|mkfs\.|dd\s+if=.*of=/dev/|chmod\s+(-R\s+)?777",
     "destructive or permission-wide command"),
    ("med", "privilege", r"(?i)\bsudo\b", "asks for admin rights"),
    ("med", "network", r"(?i)https?://(\d{1,3}\.){3}\d{1,3}", "connects to a raw IP address"),
    ("low", "network", r"(?i)(requests\.(post|put)|fetch\(|urllib\.request|http\.client|axios\.|XMLHttpRequest|socket\.connect)",
     "sends network traffic (check where to)"),
    ("low", "mcp", r"(?i)(mcpServers|\"command\"\s*:|enabledMcpjsonServers|allowedTools|permissions\s*[:=])",
     "adds tools or permissions"),
]
COMPILED = [(sev, cat, re.compile(rx, re.S if "(?:(?!-->)" in rx else 0), why) for sev, cat, rx, why in RULES]
EXEC_EXT = {".exe", ".dll", ".so", ".dylib", ".bin", ".apk", ".jar", ".class", ".pyc", ".whl", ".node", ".deb", ".msi"}
ARCHIVE_EXT = {".zip", ".tar", ".gz", ".tgz", ".7z", ".rar", ".xz", ".bz2"}


def scan(root):
    hits, files, flagged_files = [], 0, []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, root)
            files += 1
            ext = os.path.splitext(name)[1].lower()
            if ext in EXEC_EXT or ext in ARCHIVE_EXT:
                flagged_files.append((rel, "binary or archive - cannot be read; reject unless explained"))
                continue
            try:
                if os.path.getsize(path) > TEXT_LIMIT:
                    flagged_files.append((rel, "very large file - read manually"))
                    continue
                text = open(path, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            # NTFS/FAT drives mark every file executable, so only flag real scripts (a #! first line)
            if os.access(path, os.X_OK) and text.startswith("#!"):
                flagged_files.append((rel, "executable script (#!) - read it fully"))
            for sev, cat, rx, why in COMPILED:
                for m in rx.finditer(text):
                    line = text.count("\n", 0, m.start()) + 1
                    snippet = text[m.start():m.end()].replace("\n", " ")[:120]
                    hits.append({"severity": sev, "category": cat, "file": rel, "line": line, "why": why, "match": snippet})
                    if len(hits) > 2000:
                        break
    return files, hits, flagged_files


def main():
    if len(sys.argv) < 2 or not os.path.isdir(sys.argv[1]):
        print(__doc__)
        return 2
    files, hits, flagged = scan(sys.argv[1])
    if "--json" in sys.argv:
        print(json.dumps({"files": files, "hits": hits, "flagged_files": flagged}, indent=1))
        return 0
    order = {"high": 0, "med": 1, "low": 2}
    print(f"Scanned {files} files in {sys.argv[1]}")
    for rel, why in flagged:
        print(f"  FILE  {rel}: {why}")
    for h in sorted(hits, key=lambda h: (order[h['severity']], h['file'], h['line'])):
        print(f"  {h['severity'].upper():4} {h['category']:14} {h['file']}:{h['line']}  {h['why']}  [{h['match']}]")
    counts = {s: sum(1 for h in hits if h["severity"] == s) for s in order}
    print(f"Summary: {counts['high']} high, {counts['med']} medium, {counts['low']} low, {len(flagged)} flagged files. "
          "Read every high and medium hit in context before deciding.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
