import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import polib
B=Path('reviews/discourse-latest/2026-11-30')
items=json.loads((B/'current-missing-with-translations.json').read_text())
translations={
279164:'Ersätter sidofältet med en gemensam kanallista med kategorier, chattkanaler och röstkanaler.',
279166:'Visa användarens taggar i sidofältet som kanaler. Avstängd som standard tills vidare.',
279168:'Visa chattkanaler som textkanaler: alla öppna kanaler som användaren kan se, även om användaren inte har gått med i dem (kräver chattfunktionen).',
279170:'Visa webbplatsens logotyp i stället för webbplatsnamnet högst upp i kanallistan. Om ingen logotyp har angetts visas namnet ändå.',
279172:'Lägg till en länk till startsidan högst upp i menyn för servernamnet.',
279174:'Länk till AI-samtal bredvid servernamnet för dem som får starta ett (kräver Discourse AI).',
279176:'Öppna den senast besökta kanalen när användaren går till webbplatsens webbadress. Länkar till andra sidor och länken till startsidan påverkas inte. Gäller bara inloggade användare.',
279178:'Avsnitt med rubriker delar upp kanallistan och innehåller kanaler. Dialogrutan Skapa kanal lägger till kanaler i avsnitten. Kanaler som inte tillhör något avsnitt visas högst upp utan rubrik.',
279188:'Kategori-ID för forum, chattkanal-ID för text, rums-ID för voice och tagg-ID för tag.',
279190:'Grupper som visas som roller i medlemslistan, i angiven ordning. Anslutna medlemmar i varje grupp får ett eget avsnitt ovanför övriga.',
279192:'Kortnamn i URL:en för kategorin som innehåller kategorierna bakom chattkanaler som skapas i dialogrutan Skapa kanal. Kategorin skapas om den saknas och visas inte i kanallistan.',
279194:'Skapa kanal',
279196:'Skapa kanal',
279198:'Kanaltyp',
279202:'Skicka meddelanden, bilder, GIF-bilder, emojier och åsikter',
279204:'Röst',
279206:'Umgås med röst, video och skärmdelning',
279210:'Skapa en plats för strukturerade diskussioner',
279212:'Avsnitt',
279214:'Inget avsnitt',
279216:'Välj ett avsnitt för kanalen eller skriv ett nytt namn för att skapa ett.',
279220:'ny-kanal',
279222:'Privat kanal',
279224:'Endast de valda grupperna kan se den här kanalen.',
279226:'Grupper med åtkomst till kanalen',
279228:'Välj minst en grupp för en privat kanal.',
279230:'Nuvarande medlemmar i de här grupperna läggs till i röstkanalen. Personer som går med i en grupp senare får inte automatiskt åtkomst.',
279232:'Endast de första %{count} medlemmarna lades till i röstkanalen.',
279236:'Skapa kanal',
279238:'Kanalalternativ',
279240:'Avsnittsalternativ',
279244:'Byt namn',
279246:'Byt namn på avsnitt',
279254:'Ta bort avsnitt',
279256:'Ta bort avsnittet %{name}? Kanalerna blir kvar, men flyttas högst upp i listan.',
279258:'Ta bort %{name}? Det går inte att ångra.',
279260:'Markera som läst',
279264:'Alla inlägg',
279268:'Alla meddelanden',
279270:'Endast omnämnanden',
279272:'Inga aviseringar',
279280:'Flytta till avsnitt',
279282:'Inget avsnitt',
279284:'Stäng konversation',
279288:'Nytt avsnitt…',
279290:'Skapa avsnitt',
279292:'Sekretess för %{name}',
279294:'Vilka som får se den här kanalen styrs av kategorin %{category}, som forumkanalen också använder. Ändra åtkomsten i kategorins säkerhetsinställningar.',
279296:'Öppna kategorins säkerhetsinställningar',
279298:'Lägg till medlemmar i de här grupperna',
279300:'Måste alltid ingå eftersom underkategorierna använder dem: %{groups}',
279302:'Kan inte vara privat när underkategorin %{name} är öppen för alla.',
279304:'Förblir privat eftersom den överordnade kategorin %{name} är privat.',
279306:'Endast grupper som kan se %{name} kan läggas till: %{groups}.',
279308:'Nuvarande medlemmar i grupperna läggs till. Personer som går med senare får inte automatiskt åtkomst; ta bort dem via röstkanalens medlemslista.',
279310:'AI-samtal',
279312:'Tillbaka till alla kanaler',
279314:'Direktmeddelanden',
279316:'Nytt direktmeddelande eller gruppchatt',
279324:'Fästa meddelanden',
279326:'Medlemslista',
279328:'Kanalinställningar',
279330:'Lämna administrationsläget',
}
byid={x['id']:x for x in items}
if set(translations)!=set(byid):raise SystemExit(f'mapping mismatch: {set(byid)^set(translations)}')
forms=[]
for sid,target in translations.items():
 s=byid[sid]
 if s['translations']:raise SystemExit(f'Existing candidate appeared for {sid}')
 forms.append({'stringId':sid,'fileId':s['fileId'],'languageId':'sv','source':s['text'],'identifier':s.get('identifier'),'context':s.get('context'),'text':target})
(B/'batch-009-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse Core latest','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pot=polib.POFile();pot.metadata=po.metadata.copy()
for f in forms:
 e=polib.POEntry(msgctxt=str(f['stringId']),msgid=f['source'],msgstr=f['text']);e.tcomment=f['identifier'] or '';e.comment=f['context'] or '';po.append(e)
 s=polib.POEntry(msgctxt=str(f['stringId']),msgid=f['source'],msgstr='');s.tcomment=e.tcomment;s.comment=e.comment;pot.append(s)
po.save(str(B/'batch-009-reviewed.po'));pot.save(str(B/'batch-009-source.pot'))
(B/'batch-009-sv-only.txt').write_text('\n'.join(f['text'] for f in forms)+'\n')
mem=[]
for p in ['/home/yeager/.codex/worktrees/discourse-swedish-tm/sv-discourse.tmx','/home/yeager/.codex/worktrees/discourse-swedish-tm/sv-crowdin.tmx']:
 root=ET.parse(p).getroot()
 for tu in root.findall('.//tu'):
  vals={v.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):v.findtext('seg','') for v in tu.findall('./tuv')}
  if vals.get('en') and vals.get('sv'):mem.append({'source':vals['en'],'target':vals['sv'],'file':Path(p).name})
hits=[{'stringId':f['stringId'],'source':f['source'],'suggestions':[m for m in mem if m['source']==f['source']]} for f in forms if any(m['source']==f['source'] for m in mem)]
(B/'batch-009-tm-hits.json').write_text(json.dumps({'exactMatches':hits,'termReview':{'Chat channels':'Chattkanaler','chat message':'chattmeddelande','direct messages':'direktmeddelanden','groups of tags':'grupper av taggar'}},ensure_ascii=False,indent=2)+'\n')
pat=re.compile(r'%(?:\{[^}]+\}|[1-9]\$[a-zA-Z])|\$\{[^}]+\}|\{\{[^}]+\}\}')
errors=[]
for f in forms:
 if sorted(pat.findall(f['source']))!=sorted(pat.findall(f['text'])):errors.append([f['stringId'],'placeholder'])
 if 'plugin' in f['text'].lower():errors.append([f['stringId'],'banned plugin'])
 if re.search(r'(.)\1\1',f['text'],re.I):errors.append([f['stringId'],'triple-letter'])
 if ('\n' in f['source']) != ('\n' in f['text']):errors.append([f['stringId'],'newline'])
checks={'checkedStrings':len(forms),'checkedForms':len(forms),'errors':errors,'passed':not errors}
(B/'batch-009-custom-checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'strings':len(forms),'exactTmHits':len(hits),'checks':checks},ensure_ascii=False,indent=2))
