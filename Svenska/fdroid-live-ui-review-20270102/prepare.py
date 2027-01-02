from pathlib import Path
import json,polib
p=Path(__file__).parent
src=p.parent/'fdroid-live-website-review-20270102'
fixes={
'website':{
'/antifeatures/KnownVuln':'Den här appen innehåller en känd sårbarhet',
'/antifeatures/NoSourceSince':'Källkoden är inte längre tillgänglig och inga uppdateringar är möjliga',
'/app_categories/App Store & Updater':'Appbutik och uppdateringsprogram',
'/app_categories/Science & Education':'Vetenskap och utbildning',
'/app_categories/Sports & Health':'Sport och hälsa',
'/app_categories/Inventory':'Inventering',
'/package/build_metadata':'Byggmetadata',
'/package/issue_tracker':'Ärendehanterare',
'/package/suggested':'föreslagen',
'/index/screenshot':'Skärmdump av F-Droid för Android',
'/sidebars/search/noscript':'Kräver att JavaScript är aktiverat',
'/sidebars/donate/hellotux_donation':'F-Droid får 3 € per såld tröja.',
},
'website-tutorials':{
'/taler/steps/step_11':'Gå till mallarna och klicka på ”New template”',
'/swap/step_9':'När installationerna är klara finns apparna i Androids applista och under installerade appar i F-Droid.',
'/create_repo/overview/summary':'Skapa ett eget anpassat förråd med appar och använd F-Droid för att distribuera innehållet. Utbildare kan enkelt dela resurser och appar med deltagarna i en utbildning när internetanslutningen är opålitlig. Utvecklare kan använda förråd för att distribuera sina appar till särskilda målgrupper.',
}}
def ptr(obj,key):
 parts=key[1:].split('/')
 for k in parts[:-1]:obj=obj[k]
 return obj,parts[-1]
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[]; texts=[]
for slug,entries in fixes.items():
 en=json.loads((src/(slug+'.en.json')).read_text())
 sv=json.loads((src/(slug+'.sv.json')).read_text())
 for key,new in entries.items():
  a,k=ptr(en,key);b,l=ptr(sv,key)
  assert b[l]!=new
  changes.append(dict(component=slug,key=key,source=a[k],before=b[l],after=new))
  b[l]=new
  po.append(polib.POEntry(msgctxt=slug+key,msgid=a[k],msgstr=new))
  texts.append(new)
 (p/(slug+'.candidate.json')).write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(texts)+'\n')
