import json,re,yaml,polib,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent
load=lambda f:json.loads((D/f).read_text())
src=load('source-rows.json');old={int(x['stringId']):x for x in load('target-rows-before.json')};by={int(x['id']):x for x in src};translations={1523329: '%{count} användare använder fortfarande den här leverantören. Användaren måste bjudas in på nytt eller logga in via en annan leverantör.', 1527849: 'Hämta och synkronisera automatiskt information om gruppmedlemskap från identitetsleverantören.', 1586223: 'Om det här aktiveras loggar leverantören in befintliga användare vars användarnamn eller e-postadress matchar, även administratörer. Aktivera det bara om du tänker flytta befintliga användare till leverantören. Funktionen gör det möjligt att ta över befintliga konton, vilket kan innebära en säkerhetsrisk.'}
assert set(translations)=={int(x['id']) for x in src if x.get('isHidden') is False and int(x['id']) not in old}
raw=(D/'target-sv.yml').read_text();root=yaml.compose(raw);up=yaml.safe_load((D/'source-dev.yml').read_text())['en'];rel=yaml.safe_load((D/'source-v18.0.2.yml').read_text())['en'];edits=[];records=[]
def lookup(n,parts):
 for p in parts:n=next(v for k,v in n.value if k.value==p)
 return n
def sig(t):return sorted(re.findall(r'%\{[^}]+\}',t)),sorted(re.findall(r'</?[A-Za-z][^>]*>',t)),sorted(re.findall(r'https?://[^\s]+',t)),t.count('\n'),t.count('&')
for sid,val in translations.items():
 s=by[sid];path=s['identifier'].split('.');a=up;b=rel
 for k in path:
  a=a[k];b=b.get(k,{}) if isinstance(b,dict) else {}
 assert a.rstrip('\n')==s['text'].rstrip('\n')
 source=s['text']
 if isinstance(source,dict):
  assert set(source)==set(val)
  for k in source:assert sig(source[k])==sig(val[k])
 else:assert sig(source)==sig(val)
 n=lookup(root,['sv']+path);v=json.dumps(val,ensure_ascii=False,separators=(',',':'))
 if isinstance(n,yaml.MappingNode):end=n.value[-1][1].end_mark.index
 else:end=n.end_mark.index
 if isinstance(n,yaml.ScalarNode) and n.style in ('|','>'):
  line=raw.rfind('\n',0,end)+1;v+='\n'+raw[line:end]
 edits.append((n.start_mark.index,end,v));records.append({'stringId':sid,'identifier':s['identifier'],'source':source,'translation':val})
for a,b,v in sorted(edits,reverse=True):raw=raw[:a]+v+raw[b:]
(D/'reviewed-full-sv.yml').write_text(raw);(D/'reviewed-changes.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
(D/'diff.txt').write_text('\n'.join(f"{r['identifier']}\nEN {r['source']}\nSV {r['translation']}" for r in records)+'\n')
header={'Project-Id-Version':'OpenProject OpenID Connect dev','PO-Revision-Date':'2026-12-19 21:35+0000','Last-Translator':'Localization review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
def make(records,name):
 p=polib.POFile();p.metadata=header
 for r in records:
  s=r['source'];v=r['translation'];e=polib.POEntry(msgctxt=r['identifier'])
  if isinstance(s,dict):e.msgid=s['one'];e.msgid_plural=s['other'];e.msgstr_plural={0:v['one'],1:v['other']}
  else:e.msgid=s;e.msgstr=v
  p.append(e)
 p.save(str(D/name))
make(records,'reviewed-delta.po');full=[]
for s in src:
 if s.get('isHidden') is not False:continue
 sid=int(s['id']);v=translations.get(sid)
 if v is None:
  t=old[sid];v={p['pluralForm']:p['text'] for p in t['plurals']} if t.get('plurals') else t['text']
 full.append({'identifier':s['identifier'],'source':s['text'],'translation':v})
make(full,'reviewed-full-visible.po');ET.ElementTree(ET.Element('tbx',{'type':'TBX-Basic'})).write(D/'terms.tbx',encoding='utf-8',xml_declaration=True)
print('reviewed',len(records),'full',len(full))
