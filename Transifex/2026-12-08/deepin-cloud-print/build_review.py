import json
from pathlib import Path
from collections import Counter
D=Path(__file__).parent
rows=json.loads((D/'before.json').read_text())
# Targets follow the captured API row order; terms are reviewed against Deepin's
# project description and the printer-state meanings documented in IPP/print UI sources.
targets=[
'Molnutskrift',
'Deepin Molnutskrift',
'Konfigurera Deepins molnutskrift',
'Utskriften lyckades',
'%1 har skrivits ut\nTa ut utskrifterna snarast',
'Utskriften misslyckades',
'Utskriftsjobben har avbrutits; kontakta administratören',
'Autentiseringskoden för molnutskriftsservern (%1) har uppdaterats',
'Ange en ny autentiseringskod',
'Avbryt',
'Skriv ut',
'Lägg till molnskrivare',
'IP-adress',
'Ange skrivarens IP-adress',
'Autentiseringskod',
'Ange autentiseringskoden',
'Nästa',
'Ogiltig IP-adress',
'Ogiltig autentiseringskod',
'Ingen skrivare är tillgänglig; försök ansluta till en annan utskriftsserver',
'OK',
'Välj skrivaren som ska läggas till (%1)',
'(Tillagd)',
'%1 utskriftsjobb behandlas',
'Skrivaren är i viloläge',
'Deepin Molnutskrift',
'Deepin Molnutskrift är en ny utskriftslösning från Wuhan Deepin Technology Co., Ltd. Den ansluter skrivaren till nätverket och gör det möjligt att skriva ut från appar du använder till vardags. Deepin Molnutskrift kan användas från stationära och bärbara datorer, vissa surfplattor och andra nätverksenheter som du har gett utskriftsbehörighet.',
'Pausad',
'Okänt fel',
'Skrivaren är i viloläge',
'Papperstrassel',
'Slut på papper',
'Manuell matning',
'Pappersproblem',
'Frånkopplad',
'Behandlas',
'Utmatningsfacket är fullt',
'Otillgänglig',
'Låg tonernivå',
'Tonern är slut',
'Sidan är för komplicerad att skriva ut',
'Åtgärd krävs av användaren',
'Minnet är fullt',
'Luckan är öppen',
'Okänd tjänst',
'Utskriftsservern är frånkopplad',
'Skrivardrivrutinen behöver uppdateras',
]
if len(rows)!=47 or len(targets)!=len(rows): raise SystemExit(f'expected 47 rows/targets; got {len(rows)}/{len(targets)}')
for row,target in zip(rows,targets): row['target']=target; row['review_status']='reviewed-locally-unpublished'; row['review_note']='Transifex project archived; no upstream write.'
(D/'reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Full gettext catalog, using stable Transifex translation IDs for unique contexts.
header='''msgid ""
msgstr ""
"Project-Id-Version: Deepin Cloud Print\\n"
"Report-Msgid-Bugs-To: \\n"
"POT-Creation-Date: 2026-12-08 00:00+0000\\n"
"PO-Revision-Date: 2026-12-08 00:00+0000\\n"
"Last-Translator: Yeager Swedish Localization\\n"
"Language-Team: Swedish\\n"
"Language: sv\\n"
"MIME-Version: 1.0\\n"
"Content-Type: text/plain; charset=UTF-8\\n"
"Content-Transfer-Encoding: 8bit\\n"
"Plural-Forms: nplurals=2; plural=(n != 1);\\n"
'''
def q(s):
 return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n"\n"')+'"'
out=[header]
for r in rows:
 context=f"{r['resource_name']} | {r.get('context') or ''} | {r['translation_id']}"
 out += [f"#. {r['resource_name']} — {r.get('context') or 'utan kontext'}; Transifex ID: {r['translation_id']}",f'msgctxt {q(context)}',f'msgid {q(r["source"])}',f'msgstr {q(r["target"])}','']
(D/'deepin-cloud-print-reviewed.sv.po').write_text('\n'.join(out),encoding='utf-8')
(D/'reviewed-words.txt').write_text('\n'.join(r['target'].replace('\n',' ') for r in rows)+'\n',encoding='utf-8')
print('wrote',len(rows),'reviewed rows;',sum(bool(r['target']) for r in rows),'nonempty')
