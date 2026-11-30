import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import polib
B=Path(__file__).parent
src=json.load(open(B/'batch-122-current-source-and-translations.json'))[:32]
T={
250032:'Modell',250040:'Token',250042:'%{request} → %{response}',250044:'%{request} indatatoken och %{response} utdatatoken',250046:'Antal token är inte tillgängligt',250048:'Cacheläsning',250050:'Cacheskrivning',250056:'Ämne %{id}',250064:'Token (in → ut)',250066:'Tid till första token',250068:'Kostnad',250072:'AI-förfrågningar till språkmodeller och deras resultat',250076:'Inga AI-loggar matchar dessa filter.',250078:'Inga sparade AI-loggar hittades.',250080:{'one':'Visa %{count} ny logg','other':'Visa %{count} nya loggar'},250090:'AI-logg #%{id}',250098:'Försök',250100:'Avsnitt i AI-loggens nyttolast',250102:'Kopiera begäran',250104:'Kopiera svar',250106:'Kopiera svaret i råformat',250108:'Kopiera kontext',250110:'Nyttolasten är inte tillgänglig',250112:'Nyttolasten är för stor för att visas helt och har därför kortats av.',250114:'Det gick inte att hitta loggen. Den kan ha tagits bort enligt gallringsreglerna.',250116:'Det gick inte att läsa in loggen. Försök igen.',250120:'%{outcome} (%{status})',250122:'%{seconds} s',250124:'Status %{status}, väntetid %{delay} ms',250126:'Konfigurera lagringstid',250128:'Lagringstid för loggar',250130:'Loggarna sparas först med fullständigt innehåll, därefter som sammanfattningar och raderas sedan.'}
ids={x['id'] for x in src}
assert len(ids)==32 and ids==set(T)
(B/'batch-122-ids.json').write_text(json.dumps([{'id':x['id'],'fileId':x['fileId']} for x in src],indent=2)+'\n')
props=[];po=polib.POFile();po.metadata={'Project-Id-Version':'discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Swedish localization review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
issues=[]
for x in src:
 i=x['id'];source=x['text'];target=T[i]
 props.append({'stringId':i,'fileId':x['fileId'],'source':source,'text':target})
 forms=source.keys() if isinstance(source,dict) else ['none']
 for form in forms:
  a=source[form] if isinstance(source,dict) else source;b=target[form] if isinstance(target,dict) else target
  pa=set(re.findall(r'%\{[^}]+\}',a));pb=set(re.findall(r'%\{[^}]+\}',b))
  if pa!=pb:issues.append({'id':i,'plural':form,'placeholders':[sorted(pa),sorted(pb)]})
  # Prevent accidentally altered numeric/time tokens and explicit key syntax.
  for token in re.findall(r'(?<![\w])(?:#|\d+|s|ms)(?![\w])',a):
   if token not in b:issues.append({'id':i,'token':token,'target':b})
  e=polib.POEntry(msgid=a,msgstr=b,comment=x.get('context',''),msgctxt=f'crowdin-string-id:{i}')
  if isinstance(source,dict):e.msgid_plural=source.get('other',next(iter(source.values())));e.msgstr_plural={'0':target['one'],'1':target['other']}
  po.append(e)
(B/'batch-122-proposed.json').write_text(json.dumps(props,ensure_ascii=False,indent=2)+'\n')
po.save(str(B/'batch-122-reviewed.po'))
(B/'batch-122-sv-only.txt').write_text('\n'.join(re.sub(r'%\{[^}]+\}', '', y).strip() for x in T.values() for y in (x.values() if isinstance(x,dict) else [x]))+'\n')
# TM exact match against the read-only discourse TMX.
root=ET.parse('/home/yeager/.cache/swedish-tm-readonly/sv-discourse.tmx').getroot(); exact={}
for tu in root.findall('.//tu'):
 vals={v.get('lang'):v.text or '' for v in tu.findall('./tuv')}
 en=vals.get('en') or vals.get('en-US');sv=vals.get('sv') or vals.get('sv-SE')
 if en and sv:exact.setdefault(en,set()).add(sv)
match=[]
for p in props:
 ss=p['source'] if isinstance(p['source'],dict) else {'none':p['source']};tt=p['text'] if isinstance(p['text'],dict) else {'none':p['text']}
 for form,en in ss.items():
  hits=sorted(exact.get(en,set()))
  if hits:match.append({'stringId':p['stringId'],'pluralCategory':form,'source':en,'tmTargets':hits,'proposed':tt[form]})
(B/'batch-122-tm-check.json').write_text(json.dumps({'exactMatches':match,'count':len(match)},ensure_ascii=False,indent=2)+'\n')
checks={'strings':len(props),'forms':sum(len(p['text']) if isinstance(p['text'],dict) else 1 for p in props),'placeholder_digit_search_syntax_checks':'passed' if not issues else 'failed','issues':issues,'tripled_letters':'none' if not re.search(r'([A-Za-zÀ-ž])\1\1',' '.join(y for x in T.values() for y in (x.values() if isinstance(x,dict) else [x]))) else 'found','markup_accelerators_links':False}
(B/'batch-122-custom-checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'strings':len(props),'forms':checks['forms'],'issues':issues,'tmMatches':len(match),'tm':match},ensure_ascii=False,indent=2))
