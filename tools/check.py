"""Offline schema check. Each suite contains total, top-1, top-5, top-8. Use null for missing top-8."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
fields = set("experiment platform execution runtime gallery strategy counts steve_rank".split())


def validate(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if set(data) != fields:
        raise ValueError("Unexpected or missing fields")
    for key in fields - {"counts", "steve_rank"}:
        if not isinstance(data[key], str) or not re.fullmatch(r"[A-Za-z0-9._+ -]{1,80}", data[key]):
            raise ValueError(key)
    if data["platform"] not in ("android", "ios") or (path.parent != root and path.parent.name != data["platform"]):
        raise ValueError("platform")
    if data["execution"] not in ("device", "replay", "desktop"):
        raise ValueError("execution")
    if type(data["steve_rank"]) is not int or data["steve_rank"] < 1:
        raise ValueError("steve_rank")
    if set(data["counts"]) != {"development", "legacy"}:
        raise ValueError("suite names")
    for suite, row in data["counts"].items():
        total, first, five, eight = row
        if eight is None:
            eight = five
        if not all(type(x) is int for x in (total, first, five, eight)) or not (0 <= first <= five <= eight <= total and total > 0):
            raise ValueError(suite)


files = [root / "example.json"]
for platform in ("android", "ios"):
    files.extend(sorted((root / platform).glob("*.json")))
for path in files:
    try:
        validate(path)
    except Exception as exc:
        raise SystemExit(f"{path.name}: {exc}") from exc
print(f"Validated example and {len(files)-1} platform reports")
