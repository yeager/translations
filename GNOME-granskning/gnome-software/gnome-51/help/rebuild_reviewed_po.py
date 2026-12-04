import json,re
from pathlib import Path
import polib
root=Path(__file__).parent
original_path=root/'gnome-software-help.gnome-51.sv.original.po'
reviewed_path=root/'gnome-software-help.gnome-51.sv.reviewed.po'
original_text=original_path.read_text(encoding='utf-8')
reviewed_catalog=polib.pofile(str(reviewed_path))
review_by_key={(e.msgctxt,e.msgid):e for e in reviewed_catalog if not e.obsolete and e.msgid}
# Split only at blank lines, retaining the exact original block layout.
parts=re.split(r'(\n{2,})',original_text)
out=[]; changed=0; seen=set(); in_header=False
for part in parts:
    if not part.strip():
        out.append(part); continue
    if 'Project-Id-Version:' in part and 'PO-Revision-Date:' in part:
        # Header block: update only the requested translator metadata.
        header_lines=part.splitlines(keepends=True)
        for idx,line in enumerate(header_lines):
            if line.startswith('"PO-Revision-Date:'):
                header_lines[idx]='"PO-Revision-Date: 2026-12-04 20:21+0100\\n"\n'
            elif line.startswith('"Last-Translator:'):
                header_lines[idx]='"Last-Translator: Daniel Nylander <gnome@danielnylander.se>\\n"\n'
        part=''.join(header_lines)
        out.append(part); in_header=False; continue
    if not re.search(r'^msgid\s+',part,re.M) or part.lstrip().startswith('#~'):
        out.append(part); continue
    # Parse this isolated original PO entry to get its identity and current msgstr.
    try:
        entry=polib.pofile(part)
    except Exception as exc:
        raise SystemExit(f'could not parse entry block: {exc}')
    candidates=[e for e in entry if not e.obsolete and e.msgid]
    if not candidates:
        out.append(part); continue
    if not candidates:
        out.append(part); continue
    e=candidates[0]; key=(e.msgctxt,e.msgid)
    target=review_by_key.get(key)
    if target is None:
        raise SystemExit(f'missing reviewed key: {key!r}')
    seen.add(key)
    if e.msgstr != target.msgstr:
        serialized=target.__unicode__(wrapwidth=78).splitlines()
        start=next(i for i,line in enumerate(serialized) if line.startswith('msgstr'))
        formatted='\n'.join(serialized[start:])
        pattern=r'(?ms)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*'
        new_part,n=re.subn(pattern,lambda _:formatted,part,count=1)
        if n!=1: raise SystemExit(f'msgstr replacement failed: {key!r}')
        part=new_part; changed+=1
    out.append(part)
if seen != set(review_by_key):
    raise SystemExit(f'catalog keys differ: seen {len(seen)}, reviewed {len(review_by_key)}')
result=''.join(out)
reviewed_path.write_text(result,encoding='utf-8')
# Verify translations and headers after serialization.
check=polib.pofile(str(reviewed_path)); check_entries={(e.msgctxt,e.msgid):e for e in check if not e.obsolete and e.msgid}
if set(check_entries)!=set(review_by_key): raise SystemExit('serialized catalog keys changed')
for k,v in review_by_key.items():
    if check_entries[k].msgstr!=v.msgstr: raise SystemExit(f'serialized translation mismatch: {k!r}')
print('verified entries',len(check_entries),'rewritten target strings',changed,'last translator',check.metadata.get('Last-Translator'),'revision',check.metadata.get('PO-Revision-Date'))
