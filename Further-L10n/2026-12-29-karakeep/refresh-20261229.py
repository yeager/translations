from pathlib import Path
import json,csv,urllib.request
p=Path(__file__).resolve().parent
sha='5e8ffe58671ef56111d6c6ed9308ea9538f81c89'
fix={
'toasts.bookmarks.saved':'Bokmärket har sparats',
'onboarding.add_bookmark':'Lägg till ett exempelbokmärke',
'onboarding.sample_bookmark':'Bästa ramen i Kyoto',
'onboarding.page_label':'Sida {{page}} av {{total}}',
'onboarding.sample_tag_travel':'resor',
'onboarding.sample_tag_food':'mat',
'onboarding.sample_tag_japan':'japan',
'onboarding.sample_tag_ramen':'ramen',
'onboarding.sample_list_trip':'Japanresan',
'onboarding.sample_list_food':'Matställen',
'onboarding.title':'Så fungerar Karakeep',
'onboarding.first_bookmark_title':'Se hur det fungerar',
'onboarding.save_title':'Spara det du hittar',
'onboarding.save_body':'Spara länkar, anteckningar, foton och PDF-filer på ett ställe så att du har dem när du behöver dem.',
'onboarding.first_bookmark_body':'Lägg till ett exempelbokmärke och se hur Karakeep sparar sidan åt dig.',
'onboarding.auto_tags_title':'Taggar läggs till automatiskt',
'onboarding.first_bookmark_auto_tags_body':'Lägg till ett exempelbokmärke och se hur Karakeep sparar sidan och lägger till taggar.',
'onboarding.tags_title':'Tagga efter ämne',
'onboarding.tags_body':'Taggar beskriver vad ett bokmärke handlar om. När AI-taggning är aktiverad lägger Karakeep till dem åt dig.',
'onboarding.auto_tags_body':'AI läser det du sparar och taggar det efter ämne. Du kan fortfarande lägga till eller ta bort taggar själv.',
'onboarding.lists_title':'Du bestämmer över listorna',
'onboarding.lists_body':'Skapa listor för resor, projekt eller hobbyer. Ett bokmärke kan finnas i flera listor samtidigt.',
'onboarding.smart_lists_title':'Manuell eller smart',
'onboarding.smart_lists_body':'Du väljer själv vad som hamnar i en manuell lista. En smart lista fylls automatiskt med allt som matchar ett filter.',
'onboarding.back':'Tillbaka','onboarding.continue':'Fortsätt','onboarding.skip':'Hoppa över','onboarding.not_now':'Inte nu',
'onboarding.settings_label':'Så fungerar Karakeep',
'bookmark_limit.free_used_one':'Du har använt ditt {{count, number}} kostnadsfria bokmärke',
'bookmark_limit.free_used_other':'Du har använt dina {{count, number}} kostnadsfria bokmärken',
'bookmark_limit.upgrade':'Uppgradera',
'bookmark_limit.reached':'Du har nått din bokmärkesgräns på {{quota, number}}',
'sharing.limit_upgrade_hint':'Uppgradera för att spara fler bokmärken',
'sharing.limit_not_saved':'Det här sparades inte',
'sharing.limit_delete_hint':'Radera några bokmärken för att frigöra utrymme',
}
changes=[]
def merge(src,old,k=''):
 out={}
 for n,v in src.items():
  key=k+'.'+n if k else n
  if isinstance(v,dict):out[n]=merge(v,old.get(n,{}),key)
  elif n in old:out[n]=old[n]
  else:
   out[n]=fix[key]
   changes.append([key,v,out[n]])
 return out
for area,base in [('web','apps/web/lib/i18n/locales/{}/translation.json'),('mobile','apps/mobile/lib/i18n/locales/{}.json')]:
 docs={}
 for lang in ['en','sv']:
  rel=base.format(lang)
  with urllib.request.urlopen(f'https://raw.githubusercontent.com/karakeep-app/karakeep/{sha}/'+rel,timeout=30) as r:docs[lang]=json.load(r)
 rel=base.format('sv');target=p/'proposed'/rel
 merged=merge(docs['en'],json.loads(target.read_text()))
 target.write_text(json.dumps(merged,ensure_ascii=False,indent=2)+'\n')
 for lang,doc in docs.items():
  f=p/'upstream'/base.format(lang);f.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
with (p/'refresh-20261229.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['key','English','Swedish']);w.writerows(changes)
print(len(changes),'new strings')
