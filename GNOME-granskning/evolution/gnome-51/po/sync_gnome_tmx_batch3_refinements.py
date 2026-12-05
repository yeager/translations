from __future__ import annotations
from datetime import datetime, timezone
from html import escape
import hashlib, json, re
from pathlib import Path
import xml.etree.ElementTree as ET
import polib

archive=Path(__file__).parent
po=[e for e in polib.pofile(str(archive/'evolution.gnome-51.sv.reviewed.po')) if not e.obsolete]
keys={po[i].msgid:(po[i].msgctxt or '',po[i].msgstr) for i in (164,173,214)}
path=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
tmx=path.read_text(encoding='utf-8'); project='gnome:reviewed/evolution/gnome-51/po/partial-2026-12-05'
related={'gnome:reviewed/evolution/master/po','gnome:reviewed/evolution/master'}
lang='{http://www.w3.org/XML/1998/namespace}lang'; pattern=re.compile(r'(?s)<tu(?:\s[^>]*)?>.*?</tu>'); updates=[]; found={k:0 for k in keys}; updated=0
for m in pattern.finditer(tmx):
 raw=m.group(0)
 try:tu=ET.fromstring(raw)
 except ET.ParseError:continue
 props={el.get('type',''):el.text or '' for el in tu.findall('prop')}; pr=props.get('project','')
 if pr!=project and pr not in related:continue
 vals={}
 for tuv in tu.findall('tuv'):
  seg=tuv.find('seg')
  if seg is not None:vals[tuv.get(lang,'')]=''.join(seg.itertext())
 en=vals.get('en','');ctx=props.get('gettext-context','')
 if en not in keys or ctx!=keys[en][0]:continue
 found[en]+=1;target=keys[en][1]
 if vals.get('sv','')==target:continue
 sv=re.compile(r'(<tuv\s+xml:lang="sv"><seg>).*?(</seg></tuv>)',re.S)
 new,n=sv.subn(lambda x:x.group(1)+escape(target)+x.group(2),raw,count=1)
 if n!=1:raise SystemExit(f'Unable to update TM target {en!r}')
 updates.append((m.start(),m.end(),new));updated+=1
if any(found[k]==0 for k in keys):raise SystemExit(f'Missing exact TM units: {found}')
for start,end,new in sorted(updates,reverse=True):tmx=tmx[:start]+new+tmx[end:]
tmx=re.sub(r'(creationdate=")[0-9]{8}T[0-9]{6}Z(")',lambda m:m.group(1)+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+m.group(2),tmx,count=1)
ET.fromstring(tmx);tmp=path.with_name('.sv-gnome.tmx.batch3-refinements-verified');tmp.write_text(tmx,encoding='utf-8')
check=tmp.read_text(encoding='utf-8');verified={}
for m in pattern.finditer(check):
 tu=ET.fromstring(m.group(0));props={el.get('type',''):el.text or '' for el in tu.findall('prop')}
 if props.get('project')!=project:continue
 vals={}
 for tuv in tu.findall('tuv'):
  seg=tuv.find('seg')
  if seg is not None:vals[tuv.get(lang,'')]=''.join(seg.itertext())
 key=(vals.get('en',''),props.get('gettext-context',''))
 if key in [(k,keys[k][0]) for k in keys]:verified[key]=vals.get('sv','')
for en,(ctx,target) in keys.items():
 if verified.get((en,ctx))!=target:raise SystemExit(f'Final TM verification failed: {en!r}')
tmp.replace(path)
report={'catalog':'evolution/gnome-51/po','batch':'160–239 final wording harmonization','translation_units_updated':updated,'current_review_project_entries_found':found,'tmx_bytes':len(tmx.encode()),'tmx_sha256':hashlib.sha256(tmx.encode()).hexdigest(),'verification':'passed'}
(archive/'tmx-refinements-batch-3-2026-12-05.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
