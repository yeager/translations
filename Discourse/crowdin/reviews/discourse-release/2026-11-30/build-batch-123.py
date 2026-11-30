import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import polib
B=Path(__file__).parent;src=json.load(open(B/'batch-123-current-source-and-translations.json'))
T={250132:'Fullständigt innehåll',250138:'Dagar räknas från datumet då AI-förfrågan gjordes. 0 innebär att det saknas en separat gräns.',250140:'Fullständigt innehåll (dagar)',250142:'Förfrågningar och svar i råformat. Ange 0 om du vill behålla dem tills sammanfattningen raderas.',250144:'Sammanfattningar (dagar)',250146:'Metadata för granskning. 0 innebär att den sparas för alltid.',250148:'Sammanfattningar måste sparas minst lika länge som det fullständiga innehållet.',250150:'Ange ett heltal från 0 till %{max}.',250152:'En kortare lagringstid raderar data permanent vid nästa rensning. Det går inte att ångra.',250154:'Använder %{size} · Rensning körs dagligen · Användningsdata påverkas inte',250158:'Lagringstiden har sparats. Rensning körs inom 24 timmar.',250160:'Loggar sparas för alltid',250162:'Fullständiga loggar i %{summary} dagar, sedan raderas de'}
assert {x['id'] for x in src}==set(T)
props=[];po=polib.POFile();po.metadata={'Project-Id-Version':'discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Swedish localization review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
issues=[]
for x in src:
 i=x['id'];a=x['text'];b=T[i];props.append({'stringId':i,'fileId':x['fileId'],'source':a,'text':b})
 if set(re.findall(r'%\{[^}]+\}',a))!=set(re.findall(r'%\{[^}]+\}',b)):issues.append({'id':i,'type':'placeholder'})
 for token in re.findall(r'(?<![\w])(?:\d+|MB|B)(?![\w])',a):
  if token not in b:issues.append({'id':i,'token':token})
 po.append(polib.POEntry(msgid=a,msgstr=b,comment=x.get('context',''),msgctxt=f'crowdin-string-id:{i}'))
(B/'batch-123-proposed.json').write_text(json.dumps(props,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-123-reviewed.po'))
(B/'batch-123-sv-only.txt').write_text('\n'.join(re.sub(r'%\{[^}]+\}','',v).strip() for v in T.values())+'\n')
root=ET.parse('/home/yeager/.cache/swedish-tm-readonly/sv-discourse.tmx').getroot();mem={}
for tu in root.findall('.//tu'):
 vals={v.get('lang'):v.text or '' for v in tu.findall('./tuv')};en=vals.get('en') or vals.get('en-US');sv=vals.get('sv') or vals.get('sv-SE')
 if en and sv:mem.setdefault(en,set()).add(sv)
matches=[]
for p in props:
 if p['source'] in mem:matches.append({'stringId':p['stringId'],'source':p['source'],'targets':sorted(mem[p['source']]),'proposed':p['text']})
(B/'batch-123-tm-check.json').write_text(json.dumps({'exactMatches':matches,'count':len(matches)},ensure_ascii=False,indent=2)+'\n')
check={'strings':len(props),'forms':len(props),'placeholder_digit_checks':'passed' if not issues else 'failed','issues':issues,'tripled_letters':'none' if not re.search(r'([A-Za-zÀ-ž])\1\1',' '.join(T.values())) else 'found','markup_accelerators_links':False}
(B/'batch-123-custom-checks.json').write_text(json.dumps(check,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'strings':len(props),'issues':issues,'tmMatches':matches},ensure_ascii=False,indent=2))
