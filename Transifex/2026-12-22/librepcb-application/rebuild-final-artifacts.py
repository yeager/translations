import json,re,pathlib,polib,xml.etree.ElementTree as ET
D=pathlib.Path(__file__).parent
rows=json.loads((D/'rows-live.json').read_text(encoding='utf-8'))
po=polib.pofile(str(D/'librepcb-complete-review.sv.po'))
def norm(s): return re.sub(r'\\+','',s or '')
byctx={}
for r in rows: byctx.setdefault(norm(r.get('context')),[]).append(r)
missing=[]; ambiguous=[]
for e in po:
 if not e.msgid: continue
 ctx=norm(e.msgctxt); candidates=[]
 for r in byctx.get(ctx,[]):
  srcs={r['key'],*r.get('source_forms',{}).values()}
  for src in srcs:
   variants={src, re.sub(r'\((s|es)\)',r'\1',src),re.sub(r'\((s|es)\)','',src)}
   if e.msgid in variants or (e.msgid_plural and e.msgid_plural in variants): candidates.append(r);break
 if len(candidates)!=1:
  (missing if not candidates else ambiguous).append((e.msgctxt,e.msgid,e.msgid_plural,len(candidates)));continue
 r=candidates[0]; forms=r.get('target_forms',{})
 if e.msgid_plural:
  if 'one' in forms: e.msgstr_plural={0:forms['one'],1:forms.get('other',forms['one'])}
  else: missing.append((e.msgctxt,e.msgid,'missing one form',1))
 else: e.msgstr=forms.get('other',next(iter(forms.values()),''))
if missing or ambiguous: raise SystemExit(f'PO map failed; missing={missing[:10]}, ambiguous={ambiguous[:10]}')
po.save(str(D/'librepcb-complete-review.sv.po'))
for name in ['targets-live-all.txt','targets-live.txt']:
 (D/name).write_text('\n'.join(next(iter(r.get('target_forms',{}).values()),'') for r in rows)+'\n',encoding='utf-8')
# Rebuild current TUs from live API rows and preserve historical-only units from prior TMX.
prior=ET.parse(D/'prior-sv-librepcb-application.tmx').getroot(); root=ET.Element('tmx',prior.attrib); header=prior.find('header'); body=ET.SubElement(root,'body')
if header is not None: root.insert(0,header)
oldbody=prior.find('body'); cur_ids=set()
for r in rows:
 for form,source in r['source_forms'].items():
  tid=f"{r['id']}:l:sv:{form}"; cur_ids.add(tid)
  tu=ET.SubElement(body,'tu',{'tuid':tid}); ET.SubElement(tu,'prop',{'type':'context'}).text=r.get('context') or ''; ET.SubElement(tu,'prop',{'type':'review-status'}).text='row-by-row reviewed 2026-12-23'
  for lang,text in [('en',source),('sv',r['target_forms'].get(form,''))]:
   tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}); ET.SubElement(tuv,'seg').text=text
if oldbody is not None:
 for tu in oldbody.findall('tu'):
  if tu.get('tuid') not in cur_ids: body.append(tu)
ET.indent(root,space='  '); ET.ElementTree(root).write(D/'sv-librepcb-application.tmx',encoding='utf-8',xml_declaration=True)
# Structural readback checks.
parsed=ET.parse(D/'sv-librepcb-application.tmx').getroot(); tus=parsed.findall('./body/tu')
assert len(tus)==len(cur_ids)+87,(len(tus),len(cur_ids))
check={u.get('tuid'):u for u in tus}
for r in rows:
 for form,src in r['source_forms'].items():
  tu=check[f"{r['id']}:l:sv:{form}"]; vals={v.get('{http://www.w3.org/XML/1998/namespace}lang'):v.findtext('seg') for v in tu.findall('tuv')}
  assert vals=={'en':src,'sv':r['target_forms'].get(form)},(r['key'],form,vals)
print(json.dumps({'po_entries':len(po),'matched':len(po)-1,'current_rows':len(rows),'current_tus':len(cur_ids),'historical_only':87,'total_tus':len(tus)},ensure_ascii=False))
