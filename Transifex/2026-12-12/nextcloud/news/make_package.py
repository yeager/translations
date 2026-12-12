import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent;rows=json.loads((D/'news-source.json').read_text())
tr={
'Max articles per update':'Maximalt antal artiklar per uppdatering',
'Feed updates disabled — click to enable':'Flödesuppdateringar inaktiverade – klicka för att aktivera',
'Feed updates enabled — click to disable':'Flödesuppdateringar aktiverade – klicka för att inaktivera',
'Keep read status on update — click to mark updated articles unread':'Behåll lässtatus vid uppdatering – klicka för att markera uppdaterade artiklar som olästa',
'Mark updated articles unread — click to keep read status':'Markera uppdaterade artiklar som olästa – klicka för att behålla lässtatus',
'Web scraping enabled — click to disable':'Hämtning av webbartiklar är aktiverad – klicka för att inaktivera',
'Web scraping disabled — click to enable':'Hämtning av webbartiklar är inaktiverad – klicka för att aktivera',
'Delete feeds':'Ta bort flöden',
'Manage updates, reading behavior, and filters for your subscriptions.':'Hantera uppdateringar, läsbeteende och filter för dina prenumerationer.',
'1 feed':'1 flöde',
'{count} feeds':'{count} flöden',
'Mark read policy':'Regel för läsmarkering',
'Search feeds':'Sök efter flöden',
'Search by title or URL':'Sök efter titel eller URL',
'Filter by folder':'Filtrera efter mapp',
'Filter feeds with errors':'Filtrera flöden med fel',
'Feeds with errors':'Flöden med fel',
'Select all visible feeds':'Markera alla synliga flöden',
'Time when the feed was last downloaded or modified. Hover over a date for the next update and article limit.':'Tidpunkt då flödet senast hämtades eller ändrades. Håll pekaren över ett datum för att se nästa uppdatering och artikelgränsen.',
'Number of errors since the last successful feed update':'Antal fel sedan den senaste lyckade flödesuppdateringen',
'Quick toggles':'Snabbval',
'Keyword filters are configured':'Nyckelordsfilter har konfigurerats',
'No keyword filters configured':'Inga nyckelordsfilter har konfigurerats',
'Max articles per update: {count}':'Maximalt antal artiklar per uppdatering: {count}',
'No matching feeds found':'Inga matchande flöden hittades',
'Try changing or clearing the current filters.':'Prova att ändra eller rensa de aktuella filtren.',
'Reset filters':'Återställ filter',
'Disabled - current behavior':'Inaktiverat – aktuellt beteende',
'14 days':'14 dagar',
'Custom number of days':'Anpassat antal dagar',
'Feed configuration':'Flödesinställningar',
'Feed title':'Flödestitel',
'Update and content options':'Alternativ för uppdatering och innehåll',
'Scheduled feed updates':'Schemalagda flödesuppdateringar',
'Automatically check this feed for new articles':'Sök automatiskt efter nya artiklar i det här flödet',
'Do not mark modified articles as unread':'Markera inte ändrade artiklar som olästa',
'Scrape full web article':'Hämta hela artikeln från webben',
'Use the web article instead of the feed summary':'Använd artikeln från webben i stället för flödets sammanfattning',
'Note: Web scraping may be blocked by some providers.':'Obs! Vissa leverantörer kan blockera hämtning av artiklar från webben.',
'Reading behavior':'Läsbeteende',
'Automatically mark older articles as read':'Markera äldre artiklar som lästa automatiskt',
'Changes are applied to new and existing articles during the next feed update.':'Ändringarna tillämpas på nya och befintliga artiklar vid nästa flödesuppdatering.',
'Consecutive errors':'Fel i följd',
}
assert len(rows)==len(tr)==43 and {x['source'] for x in rows}==set(tr), (len(rows),set(x['source'] for x in rows)^set(tr))
targets=[{'id':x['id'],'key_id':x['key_id'],'source':x['source'],'target':tr[x['source']]} for x in rows]
(D/'news-targets.json').write_text(json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud News\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in targets:po += [f'msgctxt {q("Transifex ID: "+x["id"])}',f'msgid {q(x["source"])}',f'msgstr {q(x["target"])}','']
(D/'news-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
tmx=Element('tmx',version='1.4');SubElement(tmx,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(tmx,'body')
for x in targets:
 tu=SubElement(body,'tu',{'tuid':x['id']});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source'];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=x['target']
ElementTree(tmx).write(D/'news-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'news-targets.txt').write_text('\n'.join(x['id'] for x in targets)+'\n');print('Prepared',len(targets),'targets')
