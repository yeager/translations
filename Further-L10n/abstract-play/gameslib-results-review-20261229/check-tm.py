"""Find exact normalized English matches in installed Swedish TMX memories.
Matches are contextual suggestions and never overwrite translations.
"""
import collections, json, os, unicodedata, xml.etree.ElementTree as ET
from pathlib import Path
import polib

def normalize(s):
    return " ".join(unicodedata.normalize("NFKC", s).casefold().split())

entries = polib.pofile("../abstract-results-complete-local.po")
wanted = collections.defaultdict(list)
for index, entry in enumerate(entries):
    if entry.msgstr:
        wanted[normalize(entry.msgid)].append((index, entry.msgstr))
matches = collections.Counter()
files = sorted(Path(os.environ.get("SWEDISH_TM_DIR", "/usr/share/swedish-tm")).glob("*.tmx"))
if not files:
    raise SystemExit("No Swedish TMX files found")
lang = "{http://www.w3.org/XML/1998/namespace}lang"
for file in files:
    body = None
    for event, node in ET.iterparse(file, events=("start", "end")):
        if event == "start" and node.tag == "body":
            body = node
        if event != "end" or node.tag != "tu":
            continue
        values = {}
        for variant in node.findall("tuv"):
            segment = variant.find("seg")
            if segment is not None:
                values[variant.get(lang, "").lower().split("-")[0]] = "".join(segment.itertext())
        source, target = values.get("en"), values.get("sv")
        if source and target:
            for index, translation in wanted.get(normalize(source), []):
                matches[(index, file.name, target, normalize(target) == normalize(translation))] += 1
        node.clear()
        if body is not None:
            body.clear()
rows = [{"index": i, "memory": bank, "candidate": target, "same": same, "count": n}
        for (i, bank, target, same), n in sorted(matches.items())]
report = {"memories": [f.name for f in files], "matched_entries": len({r["index"] for r in rows}),
          "variants": rows, "note": "Exact normalized source matches only; review candidates in context."}
Path("tm.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print("Memories:", len(files), "Matched entries:", report["matched_entries"], "Variants:", len(rows))
