from pathlib import Path
import json,csv,polib,difflib,re,collections
r=Path(__file__).parent
base=Path('karakeep-sv-followup-20261230/proposed')
paths={'web':'apps/web/lib/i18n/locales/sv/translation.json','mobile':'apps/mobile/lib/i18n/locales/sv.json'}
fix={
'web':{
'version.new_release_available':'Ny versionsinformation finns tillgänglig',
'version.release_notes_description':'Här visas den senaste versionsinformationen från GitHub.',
'version.loading_release_notes':'Läser in versionsinformation …',
'version.unable_to_load_release_notes':'Det gick inte att läsa in versionsinformationen just nu. Försök igen senare.',
'version.no_release_notes':'Ingen versionsinformation publicerades för den här versionen.',
'version.release_notes_synced':'Versionsinformationen synkroniseras från GitHub.',
'lists.builder.title_placeholder':'t.ex. versionsinformation',
'settings.api_keys.regenerate_confirmation':'Detta återkallar den nuvarande nyckeln och skapar en ny. Alla applikationer som använder den nuvarande nyckeln kommer att sluta fungera.',
'settings.webhooks.auth_token_description':'Om värdet anges innehåller varje begäran HTTP-huvudet Authorization: Bearer <token>.',
},
'mobile':{
'lists.type_locked_manual':'Det här är en manuell lista. Listtypen kan inte ändras när listan har skapats.',
'lists.type_locked_smart':'Det här är en smart lista. Listtypen kan inte ändras när listan har skapats.',
}}
def get(d,k):
 for x in k.split('.'):d=d[x]
 return d
p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
with (r/'changes.tsv').open('w',newline='') as f, (r/'followup.patch').open('w') as patch:
 w=csv.writer(f,delimiter='\t');w.writerow(['area','key','source','before','after'])
 for area,updates in fix.items():
  rel=paths[area];old=(base/rel).read_text();d=json.loads(old)
  en=json.loads((r/'upstream'/f'{area}-en.json').read_text())
  for k,v in updates.items():
   parts=k.split('.');node=d
   for x in parts[:-1]:node=node[x]
   prev=node[parts[-1]];assert prev!=v
   source=get(en,k)
   assert collections.Counter(re.findall(r'\{\{.*?\}\}|<[^>]+>',prev))==collections.Counter(re.findall(r'\{\{.*?\}\}|<[^>]+>',v)),k
   node[parts[-1]]=v;w.writerow([area,k,source,prev,v]);p.append(polib.POEntry(msgctxt=area+'.'+k,msgid=source,msgstr=v))
  new=json.dumps(d,ensure_ascii=False,indent=2)+'\n'
  dest=r/'proposed'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(new)
  patch.writelines(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='a/'+rel,tofile='b/'+rel))
p.save(str(r/'qa/delta.po'));(r/'qa/text.txt').write_text('\n'.join(e.msgstr for e in p))
print(len(p),'changes')
