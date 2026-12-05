import json
import re
from collections import Counter
from pathlib import Path

import polib

base = Path(__file__).parent
po = polib.pofile(str(base / "evolution.gnome-51.sv.reviewed.po"))
pot = polib.pofile(str(base / "pot-before-batch-25-2026-12-05.pot"))
manifest = json.loads((base / "row-review-progress.json").read_text())
indices = [row["po_index"] for row in manifest["reviewed_keys"] if row.get("batch") == "batch-25"]
fmt = re.compile(r"%(?:[-+ #0]*\d*(?:\.\d+)?(?:hh|h|ll|l|z|j|t|L)?[diouxXeEfFgGaAcspn%]|[-+ #0]*\d*(?:\.\d+)?[A-Za-z])")
tag = re.compile(r"</?[A-Za-z][^>]*>|&(?:#\d+|#x[0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]+);?")
findings = []
checked = 0
forms_checked = 0
for i in indices:
    source = pot[i]
    target = po[i]
    source_forms = [source.msgid] if not source.msgid_plural else [source.msgid, source.msgid_plural]
    target_forms = [target.msgstr] if not source.msgid_plural else [target.msgstr_plural.get(0, ""), target.msgstr_plural.get(1, "")]
    for form_no, (s, t) in enumerate(zip(source_forms, target_forms)):
        checked += 1
        forms_checked += 1
        sp, tp = Counter(fmt.findall(s)), Counter(fmt.findall(t))
        if "c-format" in source.flags and sp != tp:
            findings.append({"po_index": i, "form": form_no, "type": "printf-placeholder", "source": dict(sp), "target": dict(tp)})
        elif "no-c-format" in source.flags and s.count("%") != t.count("%"):
            findings.append({"po_index": i, "form": form_no, "type": "literal-percent", "source": s.count("%"), "target": t.count("%")})
        if Counter(tag.findall(s)) != Counter(tag.findall(t)):
            findings.append({"po_index": i, "form": form_no, "type": "markup", "source": tag.findall(s), "target": tag.findall(t)})
        if s.count("\n") != t.count("\n"):
            findings.append({"po_index": i, "form": form_no, "type": "line-break", "source": s.count("\n"), "target": t.count("\n")})
        source_edges = (bool(s[:1].isspace()), bool(s[-1:].isspace()))
        target_edges = (bool(t[:1].isspace()), bool(t[-1:].isspace()))
        if source_edges != target_edges:
            findings.append({"po_index": i, "form": form_no, "type": "boundary-whitespace", "source": source_edges, "target": target_edges})
        # A single underscore is GTK's mnemonic marker; doubled underscores are literal.
        mnemonics_s = len(re.findall(r"(?<!_)_(?!_)", s))
        mnemonics_t = len(re.findall(r"(?<!_)_(?!_)", t))
        if mnemonics_s != mnemonics_t:
            findings.append({"po_index": i, "form": form_no, "type": "accelerator-count", "source": mnemonics_s, "target": mnemonics_t})

result = {
    "catalog": "evolution/gnome-51/po",
    "batch": "batch-25",
    "rows_checked": len(indices),
    "forms_checked": forms_checked,
    "findings": findings,
    "result": "pass" if not findings else "review-required",
}
(base / "structural-check-batch-25-2026-12-05.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(result, ensure_ascii=False, indent=2))
