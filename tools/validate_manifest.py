import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "asset-manifest.json").read_text())
paths = set()
errors = []
for item in manifest["assets"]:
    path = item["path"]
    relative = Path(path)
    if relative.is_absolute() or ".." in relative.parts or path in paths:
        errors.append(f"Invalid or duplicate path: {path}")
    paths.add(path)
    if item["status"] == "ready" and not (root / "assets" / relative).is_file():
        errors.append(f"Missing ready asset: {path}")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Manifest valid: {len(paths)} unique entries; planned assets may be absent.")
