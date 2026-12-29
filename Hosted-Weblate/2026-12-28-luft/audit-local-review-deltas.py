"""List archived Swedish changes against the closed Luft proposal for editor entry."""
from pathlib import Path
import csv
import json
import sys
from fluent.syntax import FluentParser, FluentSerializer, ast

root = Path(__file__).resolve().parent
checkout = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/luft-pr-reconcile")
parser = FluentParser()
serializer = FluentSerializer()

def entries(path):
    body = parser.parse(path.read_text()).body
    assert not any(isinstance(x, ast.Junk) for x in body), path
    return {("-" if isinstance(x, ast.Term) else "") + x.id.name: serializer.serialize_entry(x).strip()
            for x in body if isinstance(x, (ast.Message, ast.Term))}

rows = []
for slug, source in json.loads((root / "supplements/manifest.json").read_text()).items():
    en = entries(checkout / source)
    old = entries(checkout / source.replace("/en/", "/sv/"))
    new = entries(root / f"reviewed/supplements/{slug}/locales/sv/messages.ftl")
    assert en.keys() == old.keys() == new.keys(), slug
    for key in new:
        if old[key] != new[key]:
            rows.append((slug, key, en[key], old[key], new[key]))
with (root / "qa/local-review-deltas.tsv").open("w", newline="") as out:
    writer = csv.writer(out, delimiter="\t", lineterminator="\n")
    writer.writerow(("area", "key", "english", "previous_proposal", "local_review"))
    writer.writerows(tuple(v.replace("\\", "\\\\").replace("\n", "\\n").replace("\t", "\\t").replace("\r", "\\r") for v in row) for row in rows)
print(f"{len(rows)} changed messages")
