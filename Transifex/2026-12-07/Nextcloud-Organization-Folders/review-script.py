import json, re, requests, polib
from pathlib import Path
from datetime import datetime, timezone

base = Path(__file__).parent
rows = json.loads((base / 'nextcloud-orgfolders-before.json').read_text())
# Row-by-row editorial decisions based on the English source, UI context and established Swedish terms.
manual = {
 16:'Användaren är ansvarig för minst en resurs i organisationsmappen',
 17:'Gruppen är ansvarig för minst en resurs i organisationsmappen',
 18:'Organisationsrollen är ansvarig för minst en resurs i organisationsmappen',
 19:'Organisationen är ansvarig för minst en resurs i organisationsmappen',
 20:'Användaren ansvarar inte för någon resurs i organisationsmappen',
 21:'Gruppen ansvarar inte för någon resurs i organisationsmappen',
 22:'Organisationsrollen ansvarar inte för någon resurs i organisationsmappen',
 23:'Organisationen ansvarar inte för någon resurs i organisationsmappen',
 24:'Användaren ansvarar för organisationsmappen',
 25:'Gruppen ansvarar för organisationsmappen',
 26:'Organisationsrollen ansvarar för organisationsmappen',
 27:'Organisationen ansvarar för organisationsmappen',
 28:'Användaren ansvarar inte för organisationsmappen',
 29:'Gruppen ansvarar inte för organisationsmappen',
 30:'Organisationsrollen ansvarar inte för organisationsmappen',
 31:'Organisationen ansvarar inte för organisationsmappen',
 32:'Användaren ansvarar för underresursen %s',
 33:'Gruppen ansvarar för underresursen %s',
 34:'Organisationsrollen ansvarar för underresursen %s',
 35:'Organisationen ansvarar för underresursen %s',
 36:'Användaren ansvarar inte för någon underresurs',
 37:'Gruppen ansvarar inte för någon underresurs',
 38:'Organisationsrollen ansvarar inte för någon underresurs',
 39:'Organisationen ansvarar inte för någon underresurs',
 40:'Användaren ansvarar för resursen %s',
 41:'Gruppen ansvarar för resursen %s',
 42:'Organisationsrollen ansvarar för resursen %s',
 43:'Organisationen ansvarar för resursen %s',
 48:'Användaren har ärvt rollen som ansvarig från resursen %s',
 49:'Gruppen har ärvt rollen som ansvarig från resursen %s',
 50:'Organisationsrollen har ärvt rollen som ansvarig från resursen %s',
 51:'Organisationen har ärvt rollen som ansvarig från resursen %s',
 52:'Användaren ansvarar genom arv från organisationsmappen %s',
 53:'Gruppen ansvarar genom arv från organisationsmappen %s',
 54:'Organisationsrollen ansvarar genom arv från organisationsmappen %s',
 55:'Organisationen ansvarar genom arv från organisationsmappen %s',
 56:'Användaren har inte ärvt rollen som ansvarig',
 57:'Gruppen har inte ärvt rollen som ansvarig',
 58:'Organisationsrollen har inte ärvt rollen som ansvarig',
 59:'Organisationen har inte ärvt rollen som ansvarig',
 87:'Den här resursmallen är inte tillgänglig för den här organisationsmappen eller den här överordnade resursen',
 90:'Begäran avbröts eftersom den skulle leda till fler tillägg eller borttagningar av behörigheter än den angivna gränsen tillåter',
 91:'Begäran avbröts eftersom användaren skulle förlora de hanteringsbehörigheter som användes för att skicka begäran',
 97:'Teammappar: läge för behörighetsarv per användare',
 98:'Läget för behörighetsarv per användare i teammappar är aktiverat på den här instansen. Det stöds inte av appen Organisationsmappar, så behörigheterna i organisationsmappar fungerar inte som förväntat!',
 99:'Läget för behörighetsarv per användare i teammappar är inaktiverat. Behörigheterna i organisationsmappar fungerar som förväntat.',
 100:'Gruppmappar för din organisation, enkla och smidiga att hantera.',
 101:'Organisationsmappar är ett nytt sätt att hantera teammappar (tidigare kallade gruppmappar) och behörigheterna i dem. Funktionen är utformad för stora organisationer.\n\nFölj de här anvisningarna för att installera: https://github.com/verdigado/organization_folders?tab=readme-ov-file#how-to-install\n\n**Funktioner**:\n  - ✨ Du behöver inte längre skapa ACL-regler manuellt\n  - 🔐 Stöd för detaljerad delegering av behörigheter att hantera mappar\n  - 🔧 Hantering via webbgränssnittet och med occ-kommandon\n  - 🏢 Stöd för att lägga till organisationens struktur/hierarki, så att roller i organisationen kan väljas på ett strukturerat och intuitivt sätt',
 104:'Hantera mappen och dess behörigheter',
 158:'Kalenderansvariga',
 159:'Dessa behörigheter gäller alla medlemmar som läggs till i nästa avsnitt med behörighetsnivån ansvarig, samt alla ansvariga som ärvs från nivån ovanför.',
 160:'Dessa behörigheter gäller alla medlemmar som läggs till i nästa avsnitt med behörighetsnivån ansvarig.',
 179:'De här behörigheterna beviljades eftersom personen är ansvarig för mappen.',
 180:'De här behörigheterna beviljades eftersom gruppen är ansvarig för mappen.',
 181:'De här behörigheterna beviljades eftersom personen är ansvarig för kalendern.',
 182:'De här behörigheterna beviljades eftersom gruppen är ansvarig för kalendern.',
 185:'De här behörigheterna beviljades eftersom personen ärver behörigheten som ansvarig från {originName}.',
 186:'De här behörigheterna beviljades eftersom gruppen ärver behörigheten som ansvarig från {originName}.',
 189:'Är ansvarig för mappen',
 190:'Är ansvarig för kalendern',
 192:'Ärver behörigheten som ansvarig från {originName}',
 196:'Mappen ”{folderName}” hanteras för närvarande inte separat. Det innebär att användarna har samma behörigheter i den som i den överordnade mappen ”{parentFolderName}”.<br>Om du behöver andra behörigheter kan du konvertera mappen till en underresurs genom att klicka på Bekräfta. De ursprungliga inställningarna baseras på de behörigheter som gäller just nu.<br><br><b>Fortsätt bara om mappen behöver en egen behörighetskonfiguration. Ändringen kan inte ångras.</b>',
 214:'Ansvariga har åtkomst till inställningarna för resurser på toppnivå där arv av ansvarigbehörighet är aktiverat. Administratörer har åtkomst till inställningarna för alla resurser, oavsett arvsinställning.',
 217:'{usedStorage} av {availableStorage} används',
 231:'Återställningsguide för ögonblicksbilder',
 241:'Mapphantering för ”{folderName}”',
 242:'Kalenderhantering för ”{calendarName}”',
 258:'Detta visar alla behörigheter som har beviljats för resursen, inklusive dem som ärvts från överordnade mappar.<br>En person kan omfattas av flera behörigheter. I så fall räknas de samman. Detta är särskilt viktigt för behörigheterna för enskilda personer som visas här: de omfattar bara behörigheter som beviljats personen direkt. Personen kan också tillhöra grupper som ger ytterligare behörigheter. Växla till den andra fliken om du vill se alla behörigheter som en viss person har genom sina aktuella grupper, medlemskap och roller.',
}
for i,t in manual.items(): rows[i]['target']=t

# Refresh all source/translation state and ensure no concurrent edits before writing.
token = next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s = requests.Session(); h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'}
resource=rows[0]['resource']
def fetch(path,params):
 url='https://rest.api.transifex.com/'+path; out=[]
 while url:
  q=s.get(url,headers=h,params=params,timeout=60);q.raise_for_status(); d=q.json();out.extend(d['data']);url=d.get('links',{}).get('next');params=None
 return out
strings=fetch('resource_strings',{'filter[resource]':resource}); sm={x['id']:x['attributes'] for x in strings}
translations=fetch('resource_translations',{'filter[resource]':resource,'filter[language]':'l:sv'}); tm={x['id']:x['attributes'] for x in translations}
for x in rows:
 sid=x['id'].split(':l:',1)[0]
 assert (sm[sid].get('strings') or {}).get('other','')==x['source'], 'source changed '+x['id']
 live=((tm[x['id']].get('strings') or {}).get('other') or '')
 # Snapshot is the current fetch used in this pass; treat empty None as empty string.
 snapshot=next(y for y in json.loads((base/'nextcloud-orgfolders-before.json').read_text()) if y['id']==x['id'])
 assert live==(snapshot.get('target') or ''), 'target changed concurrently '+x['id']

changes=[]
for x in rows:
 snapshot=next(y for y in json.loads((base/'nextcloud-orgfolders-before.json').read_text()) if y['id']==x['id'])
 if x['target']!=(snapshot.get('target') or ''): changes.append(x)
# Preserve placeholders and markup tokens in every row.
for x in rows:
 for pattern in (r'%(?:\d+\$)?[sdif]',r'\{[^{}]+\}',r'<\/?(?:br|b|i|a|strong|em)[^>]*>'):
  src=sorted(re.findall(pattern,x['source'])); tgt=sorted(re.findall(pattern,x['target']))
  if src!=tgt: raise ValueError(f'format token mismatch for {x["id"]}: {src} != {tgt}')

bulk={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
for i in range(0,len(changes),100):
 batch=changes[i:i+100]
 q=s.patch('https://rest.api.transifex.com/resource_translations',headers=bulk,json={'data':[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in batch]},timeout=120)
 q.raise_for_status()
# Read every row back, including unchanged targets, and verify exact value.
after=[]
for x in rows:
 q=s.get('https://rest.api.transifex.com/resource_translations/'+x['id'],headers=h,timeout=45);q.raise_for_status(); live=((q.json()['data']['attributes'].get('strings') or {}).get('other') or '')
 assert live==x['target'], f'readback mismatch: {x["id"]}'
 after.append({**x,'readback':live})

(base/'nextcloud-orgfolders-reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(base/'nextcloud-orgfolders-after.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
receipt={'project':'Nextcloud','resource':resource,'language':'sv','date':'2026-12-07','reviewed_at':datetime.now(timezone.utc).isoformat(),'rows':[{**x,'pluralized':False,'reviewed_this_pass':True} for x in rows],'readback_verified':True,'reviewed_strings':len(rows),'changed_strings':len(changes),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex role does not allow reviewed flag (403, previously verified).'}
(base/'nextcloud-orgfolders-review-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud Organization Folders','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','MIME-Version':'1.0','Last-Translator':'Swedish review','Language-Team':'Swedish','PO-Revision-Date':datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M%z')}
for x in rows:
 po.append(polib.POEntry(msgid=x['source'],msgstr=x['target'],msgctxt=x['key']))
po.save(str(base/'nextcloud-orgfolders.sv.po'))
print('changed',len(changes),'reviewed',len(rows),'readback',len(after))
