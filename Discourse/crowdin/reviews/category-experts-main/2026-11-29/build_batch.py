import json
from pathlib import Path
base=Path('reviews/category-experts-main/2026-11-29');root=Path('original/batches/category-experts-current-20261129-123135')
src={x['id']:x for f in (537,539) for x in json.load(open(root/f'file-{f}-strings.json'))}
exact=json.load(open(base/'exact-translations.json'))
fix={
58473:'Tar för närvarande emot rekommendationer från användare',
58475:'Tar för närvarande emot frågor till kategoriexperter',
58483:'Du har rekommenderat användaren i %{count} kategorier.',
58489:'Återkalla godkännandet av kategoriexpertinlägget',
58503:{'one':'har fått %{count} rekommendation för ','other':'har fått %{count} rekommendationer för '},
58505:'Rekommendationer från (%{count})',
58517:'Utan expertsvar',
58519:'Med inlägg som väntar på godkännande',
58521:'Förslag på kategoriexpert',
58525:'Användare som rekommenderats',
58527:'Aktivera insticksmodulen för kategoriexperter',
58531:'Inlägg från kategoriexperter måste godkännas av personalen för att märkas som expertinlägg.',
58533:'Skicka privata meddelanden till kategoriexperter som påminner dem om att svara på obesvarade frågor',
58535:'Skicka privata meddelanden till personalen som påminner om att granska kategoriexpertinlägg som väntar på godkännande.',
58537:'När en användare blir expert godkänns automatiskt alla användarens tidigare inlägg i kategorin. När en användare inte längre är expert återkallas godkännandet av alla användarens inlägg.',
58539:'Högsta antal rekommendationer en användare får ge per dag',
58541:'Länka etiketterna i ämneslistan till inlägg i stället för till sökresultat',
58545:'Öka gränsen för antalet rekommendationer per dag för tl3 (vanlig användare) genom att multiplicera med detta tal',
58559:'Kategoriexpertinlägg väntar på granskning.',
58561:'Det finns [%{topic_count} frågor till kategoriexperter](%{search_url}) med minst ett kategoriexpertinlägg som väntar på godkännande.\n\nGodkänn minst ett kategoriexpertinlägg eller redigera det första inlägget och ta bort frågemarkeringen. Då försvinner ämnet från den här listan.'
}
new={
101743:'Automatisk taggning',
101745:'Den här taggen läggs automatiskt till i ämnen när ett godkänt kategoriexpertinlägg skapas. Lämna taggen tom om du vill inaktivera den automatiska taggningen.',
121903:'Kategoriexperter i Discourse',
150419:'Inlägg markeras som kategoriexpertinlägg',
150421:'Inlägg avmarkeras som kategoriexpertinlägg',
101582:'Visa kategoriexpertfilter i avancerad sökning',
102891:'Det första inlägget kan räknas som ett expertinlägg'
}
proposals=[];decisions=[]
for sid,target in fix.items():
 matches=[x for x in exact if x['stringId']==sid]
 source=src[sid]
 if isinstance(target,dict):
  for cat,text in target.items():
   old=next(x['translation'] for x in matches if x.get('pluralCategoryName')==cat)
   proposals.append({'stringId':sid,'languageId':'sv','pluralCategoryName':cat,'text':text,'addToTm':False})
   decisions.append({'stringId':sid,'identifier':source['identifier'],'source':source['text'][cat],'pluralCategoryName':cat,'before':old,'after':text,'decision':'correct','reason':'Svensk verbfras blir idiomatisk och anger att användaren fått rekommendationer; pluralformen bevaras.'})
 else:
  old=next(x['translation'] for x in matches)
  proposals.append({'stringId':sid,'languageId':'sv','text':target,'addToTm':False})
  decisions.append({'stringId':sid,'identifier':source['identifier'],'source':source['text'],'before':old,'after':target,'decision':'correct','reason':'Tydlig semantisk, grammatisk eller terminologisk brist i befintlig text.'})
for sid,target in new.items():
 source=src[sid]
 proposals.append({'stringId':sid,'languageId':'sv','text':target,'addToTm':False})
 decisions.append({'stringId':sid,'identifier':source['identifier'],'source':source['text'],'before':None,'after':target,'decision':'new','reason':'Saknad svensk text; översatt efter granskning av aktuell kontext.'})
(base/'proposed-translations.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n')
(base/'review-decisions.json').write_text(json.dumps(decisions,ensure_ascii=False,indent=2)+'\n')
(base/'candidate-swedish.txt').write_text('\n'.join((t if isinstance(t,str) else '\n'.join(t.values())) for t in fix.values())+'\n'+'\n'.join(new.values())+'\n')
# Build unique-msgid catalogs. Duplicate source text with matching target is represented once.
def q(s):return json.dumps(s,ensure_ascii=False)
seen={};po=['msgid ""','msgstr ""','"Project-Id-Version: Category Experts main\\n"','"PO-Revision-Date: 2026-11-29 12:35+0100\\n"','"Last-Translator: Swedish l10n review\\n"','"Language-Team: Swedish\\n"','"Language: sv\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"',''];pot=['msgid ""','msgstr ""','"Content-Type: text/plain; charset=UTF-8\\n"','"Language: en\\n"','']
for p in proposals:
 s=src[p['stringId']];cat=p.get('pluralCategoryName');msg=s['text'][cat] if cat else s['text'];key=msg
 if key in seen:
  if seen[key]!=p['text']:raise ValueError('same source maps to different target: '+repr(key))
  continue
 seen[key]=p['text'];po += [f"#: {s['identifier']}",f"msgid {q(msg)}",f"msgstr {q(p['text'])}",''];pot += [f"#: {s['identifier']}",f"msgid {q(msg)}",'msgstr ""','']
(base/'reviewed.po').write_text('\n'.join(po));(base/'source.pot').write_text('\n'.join(pot))
print('reviewed strings',len(src),'changes',len(proposals),'corrected forms',len(fix),'new strings',len(new))
