import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import polib
B=Path('reviews/salesforce-main/2026-11-30')
items=json.loads((B/'current-missing-with-translations.json').read_text())
translations={
279056:'Potentiella kunder',
279060:'Den inaktuella kopplingen till CRM-posten har tagits bort från Discourse',
279062:'CRM-data importerades och inaktuella kopplingar mellan CRM-poster och Discourse togs bort',
279064:'CRM-systemet returnerade inga poster',
279066:'Inga företag fanns bland de hämtade kontakterna',
279068:'Hämta från CRM',
279070:'HubSpot – företag',
279072:'Hämta användare från CRM',
279074:'Hämta företag från CRM',
279078:'Matcha CRM-poster med Discourse-användare via e-post och spara de valda fälten i Discourse.',
279080:'Hämta kontakter från HubSpot',
279082:'Hämta företag från HubSpot',
279084:'Hämta potentiella kunder från Salesforce',
279086:'Hämta kontakter från Salesforce',
279090:'Poster matchas med användare via deras e-postadresser. Endast poster som matchar en användare sparas.',
279096:'Hämta alla poster nu',
279098:'Hämta ändrade poster',
279100:'Schemalagda hämtningar tar med poster som ändrats i CRM-systemet sedan den senaste körningen.',
279110:'Fält att hämta',
279112:'De här fälten sparas som CRM-data för varje matchande post. Kopiera ett fält till ett Discourse-fält om det ska visas i användarens profil.',
279118:'När Discourse redan har ett värde',
279120:'Poster från %{provider} matchas med användare via deras e-postadresser.',
279122:'Fältet hämtas redan på en annan rad. Om du väljer det flyttas det hit.',
279124:'Fältet flyttades till en annan rad. Välj ett annat eller ta bort den här raden.',
279126:'Kopiera inte',
279130:'Discourse-fältet flyttades till en annan rad. Välj ett annat eller ta bort den här raden.',
279136:'Använd värdet från %{provider}',
279138:'Behåll Discourse-värdet',
279140:'Företag sparas för de kontakter som hämtningen av kontakter från HubSpot kopplar till användare. De visas i användarnas CRM-data när båda hämtningarna har körts.',
279142:'Företag från hämtade kontakter',
279146:'Discourse avvisade ett eller flera hämtade värden. Kontrollera de Discourse-fält som har valts och vilka värden de tillåter.',
279148:'Discourse avvisade det hämtade värdet för %{fields}. Kontrollera att värdena är tillåtna och ryms i fälten.',
279156:'%{field} skrivs över av inloggningstjänsten varje gång användaren loggar in och kan därför inte fyllas från CRM.',
279158:'%{field} skrivs redan över av synkroniseringen ”%{configuration}”. Två hämtningar kan dela ett Discourse-fält bara om minst en av dem behåller det befintliga värdet.',
279160:'De här mappningarna skulle skapa en cirkel där värden kopieras tillbaka till ursprungsfältet: %{path}. Ta bort en mappning eller ställ in en så att det befintliga värdet behålls.',
279162:'Fullständigt namn (Förnamn + Efternamn)',
}
if len(translations)!=36:raise SystemExit('wrong target count')
byid={x['id']:x for x in items};forms=[]
for sid,tgt in translations.items():
 s=byid[sid]
 if s['translations']:raise SystemExit(f'Unexpected existing suggestion {sid}')
 forms.append({'stringId':sid,'fileId':s['fileId'],'languageId':'sv','source':s['text'],'identifier':s.get('identifier'),'context':s.get('context'),'text':tgt,'pluralCategoryName':None})
(B/'batch-013-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse Salesforce','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pot=polib.POFile();pot.metadata=po.metadata.copy()
for f in forms:
 e=polib.POEntry(msgctxt=str(f['stringId']),msgid=f['source'],msgstr=f['text']);e.tcomment=f['identifier'] or '';e.comment=f['context'] or '';po.append(e)
 s=polib.POEntry(msgctxt=str(f['stringId']),msgid=f['source'],msgstr='');s.tcomment=e.tcomment;s.comment=e.comment;pot.append(s)
po.save(str(B/'batch-013-reviewed.po'));pot.save(str(B/'batch-013-source.pot'))
(B/'batch-013-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
# TM exact-source lookup, candidate text only (no auto-acceptance).
mem=[]
for p in ['/home/yeager/.codex/worktrees/discourse-swedish-tm/sv-discourse.tmx','/home/yeager/.codex/worktrees/discourse-swedish-tm/sv-crowdin.tmx']:
 root=ET.parse(p).getroot()
 for tu in root.findall('.//tu'):
  vals={v.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):v.findtext('seg','') for v in tu.findall('./tuv')}
  if vals.get('en') and vals.get('sv'):mem.append({'source':vals['en'],'target':vals['sv'],'file':Path(p).name})
hits=[]
for f in forms:
 for m in mem:
  if m['source']==f['source']:hits.append({'stringId':f['stringId'],**m})
(B/'batch-013-tm-hits.json').write_text(json.dumps(hits,ensure_ascii=False,indent=2)+'\n')
# Atomic placeholder, protected identifier, repeated-letter and banned-term checks.
pat=re.compile(r'%(?:\{[^}]+\}|[1-9]\$[a-zA-Z])|\$\{[^}]+\}|\{\{[^}]+\}\}')
errors=[]
for f in forms:
 if sorted(pat.findall(f['source']))!=sorted(pat.findall(f['text'])):errors.append([f['stringId'],'placeholder'])
 if 'plugin' in f['text'].lower():errors.append([f['stringId'],'banned plugin'])
 if re.search(r'(.)\1\1',f['text'],re.I):errors.append([f['stringId'],'triple-letter'])
 if '\n' in f['source'] != ('\n' in f['text']):errors.append([f['stringId'],'newline'])
 if re.search(r'<\/?[A-Za-z][^>]*>',f['source']) and not re.search(r'<\/?[A-Za-z][^>]*>',f['text']):errors.append([f['stringId'],'markup'])
checks={'checkedStrings':len(forms),'checkedForms':len(forms),'errors':errors,'passed':not errors}
(B/'batch-013-custom-checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'strings':len(forms),'exactTmHits':len(hits),'checks':checks},ensure_ascii=False,indent=2))
