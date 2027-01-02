#!/usr/bin/env python3
"""Wrap the held kmag candidate in batch 493 without changing its wording."""
import json
from pathlib import Path
from ddtp_send_parallel import validate

rows=json.loads(Path('DDTP-parent-reviewed-493.json').read_text())
row=next(r for r in rows if r['package']=='kmag')
row['candidate_long']=row['candidate_long'].replace(
    'många slags personer: forskare,','många slags personer:\n forskare,')
for row in rows:
    validate(dict(row,language_checked=True))
notes=json.loads(Path('DDTP-parent-reviewed-493-notes.json').read_text())
for name,data in [('DDTP-parent-reviewed-493-v2.json',rows),
                  ('DDTP-parent-reviewed-493-v2-notes.json',notes)]:
    with Path(name).open('x') as out:
        json.dump(data,out,ensure_ascii=False,indent=2)
        out.write('\n')
