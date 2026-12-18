"""Offline preflight. Review history and prose manually as well."""
from pathlib import Path
import json, re
root = Path(__file__).resolve().parents[1]
risk = re.compile(r"(?i)(?:[a-z]:[\\/]+users[\\/]+|/(?:home|Users)/)(?!test/|example/|demo/)[\w.-]+|(?:gh[pous]_|sk-)[\w-]{20,}|-----BEGIN [\w ]*PRIVATE KEY-----|[\w.+-]+@[\w.-]+\.[a-z]{2,}|https?://[^/\s]+:[^/\s]+@")
bad = []
for p in root.rglob("*"):
    n = p.relative_to(root)
    if n.parts[0] == ".git" or "__pycache__" in n.parts:
        continue
    if p.is_symlink() or p.name in {".system", ".agents", ".codex", ".git"}:
        bad.append(n)
        continue
    if not p.is_file():
        continue
    try:
        text = p.read_text("utf-8")
    except UnicodeError:
        bad.append(n)
        continue
    if risk.search(str(n) + "\n" + text) or p.name.startswith((".env", "author-samples", "edit-log")) or (p.suffix == ".jsonl" and n.as_posix() != "skills/deep-paraphrase-ru/evals/cases.jsonl") or p.suffix in {".log", ".key", ".pem", ".zip"}:
        bad.append(n)
    if p.name == "pattern-library.json" and json.loads(text).get("entries") != []:
        bad.append(n)
for n in bad:
    print("Review:", n)
print("Skills:", len(list((root / "skills").glob("*/SKILL.md"))), "flags:", len(bad))
raise SystemExit(bool(bad))
