import json, csv
from pathlib import Path
for p in Path("data").glob("*"):
    if p.suffix in (".json", ".jsonld"):
        json.loads(p.read_text(encoding="utf-8"))
routes = json.loads(Path("data/routes.json").read_text(encoding="utf-8"))["routes"]
with open("data/routes.csv", encoding="utf-8-sig") as f:
    assert list(csv.DictReader(f)) == routes
assert len({(r["origin"], r["destination"]) for r in routes}) == len(routes)
assert all(r["url"].startswith("https://takse.ru/") for r in routes)
print("OK")
