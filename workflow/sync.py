"""Copy only shared instructions. Never replace locally edited files."""
import argparse
import hashlib
import json
from pathlib import Path

source = Path(__file__).resolve().parent / "skills" / "project-workflow"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("project", type=Path)
parser.add_argument("--apply", action="store_true")
args = parser.parse_args()
root = args.project.resolve(strict=True)
if not root.is_dir():
    parser.error("Expected an existing project directory")
dest = root / ".agents/skills/project-workflow"
if dest.resolve() != dest or dest.resolve() == source:
    parser.error("Use a regular destination directory")
state = dest / ".workflow-sync.json"
if state.is_symlink():
    parser.error("Unsafe state path")
old = json.loads(state.read_text("utf8")) if state.exists() else {}
files = {}
hashes = {}
for name in ["SKILL.md", "agents/openai.yaml"]:
    target = dest / name
    if target.resolve() != target:
        parser.error("Unsafe target path")
    data = (source / name).read_bytes()
    hashes[name] = hashlib.sha256(data).hexdigest()
    if target.exists():
        current = hashlib.sha256(target.read_bytes()).hexdigest()
        if current == hashes[name]:
            continue
        if current != old.get(name):
            parser.error(f"Local changes detected in {target}")
    files[target] = data
print("Apply" if args.apply else "Preview", list(map(str, files)))
if args.apply:
    for target, data in files.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    state.write_text(json.dumps(hashes, indent=2), encoding="utf8")
