import json,re,polib
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text())
if len(rows)!=1266 or any(not r['target'] for r in rows):raise ValueError('catalog not complete')
def sig(s):
 printf=re.findall(r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn]',s)
 braces=sorted(re.findall(r'\{[^{}]*\}',s))
 return (sorted(printf),braces,s.count('##{}'))
problems=[]
for r in rows:
 if sig(r['source'])!=sig(r['target']):problems.append({'translation_id':r['translation_id'],'source':r['source'],'target':r['target'],'source_signature':sig(r['source']),'target_signature':sig(r['target'])})
if problems:(D/'format-mismatches.json').write_text(json.dumps(problems,ensure_ascii=False,indent=2)+'\n');print('FORMAT_MISMATCHES',len(problems));raise SystemExit(2)
p=polib.POFile();p.metadata={'Project-Id-Version':'PCSX-Redux','PO-Revision-Date':'2026-12-10 09:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 flags=['c-format'] if re.search(r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn]',r['source']) else []
 p.append(polib.POEntry(msgctxt=r['translation_id'],msgid=r['source'],msgstr=r['target'],flags=flags))
p.save(str(D/'pcsx-redux-sv-reviewed-20261210.po'))
# Plain targets for language and spelling QA; preserve meaningful text, strip code/placeholders.
plain=[]
for r in rows:
 s=r['target'];s=re.sub(r'<[^>]+>',' ',s);s=re.sub(r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlLzjt]*[diuoxXfFeEgGaAcspn]',' ',s);s=re.sub(r'\{[^{}]*\}',' ',s);s=re.sub(r'##\{\}',' ',s);s=re.sub(r'\b(?:GPU|GTE|SPU|VRAM|GDB|SBI|BIOS|EDC|ECC|CRC|CD-ROM|MSF|PSYQo|PocketStation|SoundFont|MFC2|CFC2|SWC2|GP1|RTPS|RTPT|Callgrind|Callgrind|Callgrind|pprof|PSP|OpenGL|RAM|KiB|MB|MiB|KiB|KiB|KiB)\b',' ',s);plain.append(re.sub(r'\s+',' ',s).strip())
(D/'targets-plain.txt').write_text('\n'.join(plain)+'\n')
(D/'format-check.json').write_text(json.dumps({'entries':len(rows),'nonempty':sum(bool(r['target']) for r in rows),'placeholder_mismatches':0,'newline_mismatches':sum(r['source'].count('\n')!=r['target'].count('\n') for r in rows),'format_rules':['printf placeholders','Python-style brace placeholders','ImGui ##{} markers']},ensure_ascii=False,indent=2)+'\n')
print('EXPORTED',len(rows),'format mismatches',len(problems))
