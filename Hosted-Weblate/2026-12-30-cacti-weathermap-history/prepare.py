from pathlib import Path
import polib,json,hashlib
root=Path(__file__).resolve().parent
fix={
'An active session is required for Undo and Redo.':'En aktiv session krävs för att ångra och göra om.',
'This map has changed. Reload the editor before using Undo or Redo.':'Den här kartan har ändrats. Läs in redigeraren på nytt innan du ångrar eller gör om.',
'Unable to restore this map. A configuration or image may have changed. Reload the editor.':'Det gick inte att återställa kartan. En konfiguration eller bild kan ha ändrats. Läs in redigeraren på nytt.',
'Undo':'Ångra','Redo':'Gör om',
'No map changes to undo or redo.':'Det finns inga kartändringar att ångra eller göra om.',
'Undo: %s steps; Redo: %s steps.':'Ångra: %s steg; Gör om: %s steg.',
'Save or cancel the open dialog before using Undo or Redo.':'Spara eller avbryt i den öppna dialogrutan innan du ångrar eller gör om.',
'Undo and Redo require browser session storage.':'För att ångra och göra om krävs sessionslagring i webbläsaren.',
}
po=polib.pofile(str(root.parent/'cacti-sv/remote-after/weathermap.po'))
rows=[]
for e in po:
 if e.msgid in fix and not e.obsolete and not e.fuzzy:
  rows.append(dict(component='weathermap',source=e.msgid,before=e.msgstr,after=fix[e.msgid]))
assert len(rows)==len(fix)
(root/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
out=polib.POFile();out.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv','MIME-Version':'1.0','Content-Transfer-Encoding':'8bit','Project-Id-Version':'WeatherMap','PO-Revision-Date':'2026-12-30 00:00+0000','Last-Translator':'Swedish translation team','Language-Team':'Swedish'}
for r in rows:out.append(polib.POEntry(msgid=r['source'],msgstr=r['after']))
out.save(str(root/'review.po'))
