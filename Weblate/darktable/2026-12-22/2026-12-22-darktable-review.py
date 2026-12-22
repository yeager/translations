import json, polib
from pathlib import Path
base=Path(__file__).parent
src=polib.pofile(str(base/'2026-12-22-darktable-ui-en.po'))
old=polib.pofile(str(base/'2026-12-22-darktable-upstream-sv-5.8.0.po'))
def key(e): return (e.msgctxt,e.msgid,e.msgid_plural)
oldmap={key(e):e for e in old if not e.obsolete}
corrections={
 'working...':'arbetar…',
 'clipping threshold for the black point,\nin EV, relatively to white (0 EV).\n8 bits sRGB clips blacks at -12.69 EV,\n8 bits Adobe RGB clips blacks at -19.79 EV,\n16 bits sRGB clips blacks at -20.69 EV,\ntypical fine-art mat prints produce black at -5.30 EV,\ntypical color glossy prints produce black at -8.00 EV,\ntypical B&W glossy prints produce black at -9.00 EV.':'Tröskel för klippning vid svartpunkten,\ni EV relativt vitt (0 EV).\n8-bitars sRGB klipper svärtan vid -12.69 EV,\n8-bitars Adobe RGB klipper svärtan vid -19.79 EV,\n16-bitars sRGB klipper svärtan vid -20.69 EV,\ntypiska matta konstutskrifter ger svärta vid -5.30 EV,\ntypiska glansiga färgutskrifter ger svärta vid -8.00 EV,\ntypiska glansiga svartvita utskrifter ger svärta vid -9.00 EV.',
 "can't change image in GIMP plugin mode":"Bilden kan inte ändras när darktable körs som insticksmodul i GIMP",
}
for e in old:
 if e.obsolete: continue
 if e.msgid.startswith('[PATH creation]'):
  corrections[e.msgid]=e.msgstr.replace('[PATH','[SLINGA',1)
 elif e.msgid.startswith('[PATH on node]'):
  corrections[e.msgid]=e.msgstr.replace('[PATH','[SLINGA',1)
 elif e.msgid.startswith('[PATH on feather]'):
  corrections[e.msgid]=e.msgstr.replace('[PATH','[SLINGA',1)
 elif e.msgid.startswith('[PATH on segment]'):
  corrections[e.msgid]=e.msgstr.replace('[PATH','[SLINGA',1)
 elif e.msgid.startswith('[PATH]'):
  corrections[e.msgid]=e.msgstr.replace('[PATH','[SLINGA',1)
translations={
 'half-frame':'Halvformat',
 'set 1-star rating for selected images':'Sätt stjärnbetyget till 1 för markerade bilder',
 'set 2-star rating for selected images':'Sätt stjärnbetyget till 2 för markerade bilder',
 'set 3-star rating for selected images':'Sätt stjärnbetyget till 3 för markerade bilder',
 'set 4-star rating for selected images':'Sätt stjärnbetyget till 4 för markerade bilder',
 'set 5-star rating for selected images':'Sätt stjärnbetyget till 5 för markerade bilder',
 'clear star rating of selected images':'Rensa stjärnbetyget för markerade bilder',
 '$(IMAGE.ID[n]) - image ID, zero-padded to n digits':'$(IMAGE.ID[n]) – bild-ID med inledande nollor tills det innehåller n siffror',
 '$(IMAGE.ID.NEXT[n]) - next image ID to be assigned on import, zero-padded to n digits':'$(IMAGE.ID.NEXT[n]) – nästa bild-ID vid import, med inledande nollor tills det innehåller n siffror',
 'tuned GPU memory':'Finjustering av GPU-minne',
 'if enabled on a system with multiple OpenCL devices you may specify a safety margin per device (headroom, default is 600MB)':'Om det aktiveras på ett system med flera OpenCL-enheter kan du ange en säkerhetsmarginal per enhet (extra minnesutrymme, standardvärde 600 MB)',
}
# Standard film and sensor format names are intentional technical labels and remain unchanged.
for raw in ['35mm','IMAX 15-perf','VistaVision','6x9','6x7','8x10','4x5','65mm 5-perf','Super 35','Super 16','16mm','Super 8','6x6']:
 translations[raw]=raw
reviewed=polib.POFile()
reviewed.metadata=dict(old.metadata)
reviewed.metadata['Language']='sv'
reviewed.metadata['Content-Type']='text/plain; charset=UTF-8'
reviewed.metadata['Content-Transfer-Encoding']='8bit'
reviewed.metadata['Plural-Forms']='nplurals=2; plural=(n != 1);'
new_count=0; reused=0; corrected=0
for se in src:
 if se.obsolete: continue
 ne=polib.POEntry(msgid=se.msgid,msgstr='',msgctxt=se.msgctxt,msgid_plural=se.msgid_plural,occurrences=list(se.occurrences),flags=list(se.flags),comment=se.comment,tcomment=se.tcomment)
 oe=oldmap.get(key(se))
 if oe:
  ne.msgstr=oe.msgstr
  ne.msgstr_plural=dict(oe.msgstr_plural)
  ne.flags=list(oe.flags)
  ne.comment=oe.comment
  ne.tcomment=oe.tcomment
  if se.msgid in corrections:
   ne.msgstr=corrections[se.msgid]
   corrected+=1
  if ne.msgstr or any(ne.msgstr_plural.values()): reused+=1
 else:
  if se.msgid not in translations: raise SystemExit('Missing manual translation: '+repr(se.msgid))
  if se.msgid_plural: raise SystemExit('Unexpected plural in new strings: '+repr(se.msgid))
  ne.msgstr=translations[se.msgid]
  new_count+=1
 reviewed.append(ne)
full=base/'2026-12-22-darktable-sv-reviewed.po'
reviewed.save(str(full))
delta=polib.POFile(); delta.metadata=dict(reviewed.metadata)
reviewmap={key(e):e for e in reviewed}
for se in src:
 if se.obsolete: continue
 if key(se) not in oldmap or se.msgid in corrections:
  delta.append(reviewmap[key(se)])
delta.save(str(base/'2026-12-22-darktable-sv-delta.po'))
summary={'project':'darktable','component':'darktable-ui','source_entries':len([e for e in src if not e.obsolete]),'existing_upstream_translations_reused':reused,'new_translations':new_count,'existing_translations_corrected':corrected,'untranslated':sum(not e.msgstr and not any(e.msgstr_plural.values()) for e in reviewed),'fuzzy':sum('fuzzy' in e.flags for e in reviewed),'source_release':'release-5.8.0'}
(base/'2026-12-22-darktable-review-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(summary)
