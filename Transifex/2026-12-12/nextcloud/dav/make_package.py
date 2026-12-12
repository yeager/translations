import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent; rows=json.loads((D/'dav-source.json').read_text())
tr={
'{actor} created {event} in calendar {calendar}':'{actor} skapade händelsen {event} i kalendern {calendar}',
'You created {event} in calendar {calendar}':'Du skapade händelsen {event} i kalendern {calendar}',
'{actor} deleted {event} from calendar {calendar}':'{actor} tog bort händelsen {event} från kalendern {calendar}',
'You deleted {event} from calendar {calendar}':'Du tog bort händelsen {event} från kalendern {calendar}',
'{actor} updated {event} in calendar {calendar}':'{actor} uppdaterade händelsen {event} i kalendern {calendar}',
'You updated {event} in calendar {calendar}':'Du uppdaterade händelsen {event} i kalendern {calendar}',
'{actor} moved {event} from calendar {sourceCalendar} to calendar {targetCalendar}':'{actor} flyttade händelsen {event} från kalendern {sourceCalendar} till kalendern {targetCalendar}',
'You moved {event} from calendar {sourceCalendar} to calendar {targetCalendar}':'Du flyttade händelsen {event} från kalendern {sourceCalendar} till kalendern {targetCalendar}',
'{actor} restored {event} of calendar {calendar}':'{actor} återställde händelsen {event} i kalendern {calendar}',
'You restored {event} of calendar {calendar}':'Du återställde händelsen {event} i kalendern {calendar}',
'%1$s (in %2$s)':'%1$s (i %2$s)',
'%1$s (%2$s ago)':'%1$s (för %2$s sedan)',
"Due on %1$s by %2$s":"Förfaller %1$s kl. %2$s",
"The DAV system address book is not fully up to date yet. Run \"occ dav:sync-system-addressbook\" to update it now.":"DAV-systemets adressbok är ännu inte helt uppdaterad. Kör kommandot \"occ dav:sync-system-addressbook\" för att uppdatera den nu.",
}
assert len(rows)==len(tr)==14 and {x['source'] for x in rows}==set(tr)
targets=[{'id':x['id'],'key_id':x['key_id'],'source':x['source'],'target':tr[x['source']]} for x in rows]
(D/'dav-targets.json').write_text(json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Server DAV\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in targets:po += [f'msgctxt {q("Transifex ID: "+x["id"])}',f'msgid {q(x["source"])}',f'msgstr {q(x["target"])}','']
(D/'dav-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
tmx=Element('tmx',version='1.4');SubElement(tmx,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(tmx,'body')
for x in targets:
 tu=SubElement(body,'tu',{'tuid':x['id']});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source'];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=x['target']
ElementTree(tmx).write(D/'dav-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'dav-targets.txt').write_text('\n'.join(x['id'] for x in targets)+'\n')
print('Prepared',len(targets),'targets')
