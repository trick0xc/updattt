#!/usr/bin/env python3
# uso: python publish.py <VERSION_NAME> <VERSION_CODE> [changelog ...]
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if len(sys.argv) < 3:
    print("uso: python publish.py 3.50.1 35001 \"linha do changelog\" ...")
    sys.exit(1)
name, code = sys.argv[1], int(sys.argv[2])
notes = sys.argv[3:]
p = HERE / "update.json"
d = json.loads(p.read_text(encoding="utf-8"))
d["VERSION_NAME"] = name
d["VERSION_CODE"] = code
if notes:
    d["CHANGELOG"] = notes
p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
subprocess.run(["git", "-C", str(HERE), "add", "update.json"], check=True)
subprocess.run(["git", "-C", str(HERE), "commit", "-m", f"update v{name} ({code})"], check=True)
subprocess.run(["git", "-C", str(HERE), "push", "origin", "main"], check=True)
print("publicado:", name, code)
