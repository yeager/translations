from __future__ import annotations
from datetime import datetime, timezone
from html import escape
import hashlib, json, re
from pathlib import Path
import xml.etree.ElementTree as ET
import polib

archive=Path(__file__).parent
po=[e for e in polib.pofile(str(archive/'evolution.gnome-51.sv.reviewed.po')) if not e.obsolete]
manifest=json.loads((archive/'row-review-progress.json').read_text())
selected=set(range(160,240))
assert selected <= {r['po_index'] for r in manifest['reviewed_keys']}
tmx_path=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
tmx=tmx_path.read_text(encoding='utf-8')
XML_LANG='{http://www.w3.org/XML/1998/namespace}lang'
project='gnome:reviewed/evolution/gnome-51/po/partial-2026-12-05'
context='GNOME catalog: evolution/gnome-51/po; partial row review 2026-12-05'
unit_re=re.compile(r'(?s)<tu(?:\s[^>]*)?>.*?</tu>')
existing={}
for match in unit_re.finditer(tmx):
    try: tu=ET.fromstring(match.group(0))
    except ET.ParseError: continue
    props={el.attrib.get('type',''):el.text or '' for el in tu.findall('prop')}
    if props.get('project')!=project: continue
    vals={}
    for tuv in tu.findall('tuv'):
        seg=tuv.find('seg')
        if seg is not None: vals[tuv.attrib.get(XML_LANG,'')]=''.join(seg.itertext())
    existing[(vals.get('en',''),props.get('gettext-context',''))]=vals.get('sv','')
rows=[]
for i in sorted(selected):
    e=po[i]
    if e.msgid_plural:
        for form,source in ((0,e.msgid),(1,e.msgid_plural)):
            target=e.msgstr_plural.get(form,'')
            if target: rows.append((source,e.msgctxt or '',target))
    elif e.msgid and e.msgstr:
        rows.append((e.msgid,e.msgctxt or '',e.msgstr))
added=[]
for source,ctx,target in rows:
    key=(source,ctx)
    if key in existing:
        if existing[key]!=target: raise SystemExit(f'Existing TM target mismatch: {source!r}')
        continue
    ctx_prop=f'      <prop type="gettext-context">{escape(ctx)}</prop>\n' if ctx else ''
    added.append('    <tu>\n'
        f'      <prop type="project">{project}</prop>\n'
        f'      <prop type="context">{context}</prop>\n'
        +ctx_prop
        +f'      <tuv xml:lang="en"><seg>{escape(source)}</seg></tuv>\n'
        +f'      <tuv xml:lang="sv"><seg>{escape(target)}</seg></tuv>\n'
        +'    </tu>')
if tmx.count('</body>')!=1: raise SystemExit('TMX body marker is not unique')
tmx=tmx.replace('</body>','\n'.join(added)+'\n  </body>',1)
tmx=re.sub(r'(creationdate=")[0-9]{8}T[0-9]{6}Z(")',lambda m:m.group(1)+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+m.group(2),tmx,count=1)
ET.fromstring(tmx)
tmp=tmx_path.with_name('.sv-gnome.tmx.batch3-verified')
tmp.write_text(tmx,encoding='utf-8')
check=tmp.read_text(encoding='utf-8')
verified={}
for match in unit_re.finditer(check):
    tu=ET.fromstring(match.group(0)); props={el.attrib.get('type',''):el.text or '' for el in tu.findall('prop')}
    if props.get('project')!=project: continue
    vals={}
    for tuv in tu.findall('tuv'):
        seg=tuv.find('seg')
        if seg is not None: vals[tuv.attrib.get(XML_LANG,'')]=''.join(seg.itertext())
    verified[(vals.get('en',''),props.get('gettext-context',''))]=vals.get('sv','')
for source,ctx,target in rows:
    if verified.get((source,ctx))!=target: raise SystemExit(f'TMX verification failed: {source!r}')
if len(verified)!=len(existing)+len(added): raise SystemExit('Unexpected TM project-unit count')
tmp.replace(tmx_path)
report={'catalog':'evolution/gnome-51/po','batch':'POT entries 160–239','reviewed_rows':80,'TM_units_for_batch':len(rows),'TM_units_added':len(added),'TM_units_updated':0,'reviewed_project_units_after':len(verified),'tmx_bytes':len(tmx.encode()),'tmx_sha256':hashlib.sha256(tmx.encode()).hexdigest(),'verification':'passed'}
(archive/'tmx-update-batch-3-2026-12-05.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
