import json
import polib
from pathlib import Path
base=Path('GNOME-granskning/fractal/main/po')
review_path=base/'review-2026-12-07/row-review.json'
rows=json.loads(review_path.read_text())
po_path=base/'fractal.main.sv.reviewed-2026-12-07.po'
po=polib.pofile(str(po_path))
fixes={
  1000:('Gå med i rummet och lägg det i Låg prioritet','Gjorde det tydligt att rummet läggs till i kategorin Låg prioritet; följer källkodens kategoribeteende.'),
  1004:('Lämna rummet','Lade till bestämd form eftersom åtgärden gäller det valda rummet.'),
  1005:('Flytta till Favoriter','Bevarade kategorinamnet som mål för åtgärden.'),
  1006:('Gå med i rummet igen och lägg till det i Favoriter','Gjorde den återanslutningen och kategoriplaceringen tydliga enligt källkodskommentaren.'),
  1007:('Gå med i rummet igen','Använde Fractals etablerade Matrix-formulering ”gå med i ett rum”.'),
  1008:('Gå med i rummet igen och lägg det i Låg prioritet','Gjorde återanslutningen och kategoriplaceringen tydliga enligt källkodskommentaren.'),
  1010:('Sök efter rum via adress eller länk','Rättade oidiomatiskt ”sök rum efter” och behöll sökning med adress eller länk.'),
  1017:('Sök i rumslistan','Förtydligade att sökningen görs i listan.'),
  1020:('Första rummet med olästa meddelanden','Lade till bestämd form för den första posten i rumslistan.'),
  1026:('Tidsgränsen för anslutningen överskreds.','Använde en naturlig svensk formulering för anslutningens timeout.'),
  1029:('Kontot har inaktiverats.','Gjorde statusmeddelandet idiomatiskt.'),
  1030:({'0':'Gränsen för antalet anrop har överskridits. Försök igen om 1 sekund.','1':'Gränsen för antalet anrop har överskridits. Försök igen om {n} sekunder.'},'Använde tydlig svensk formulering för API-anropsgräns och bevarade {n} i pluralformen.'),
  1031:('Gränsen för antalet anrop har överskridits. Försök igen senare.','Använde samma term som i pluralmeddelandet om anropsgränsen.'),
  1036:('Kunde inte hitta hemservern.','Översatte Matrix-discovery med ett idiomatiskt svenskt verb.'),
  1037:('Kunde inte öppna databasen.','Källkoden visar att detta gäller SQLite-lagringen; ”databasen” beskriver den konkreta resursen.'),
  1040:('Kunde inte skapa ett unikt sessions-ID','Lade till artikel och använde det etablerade tekniska uttrycket sessions-ID.'),
  1041:('Kunde inte komma åt sessionstoken','Behöll Matrix-termen token och gjorde den sammansatt med session.'),
}
changes=[]
for i in range(1001,1048):
    row=rows[i-1]
    entry=po.find(row['msgid'],msgctxt=row.get('msgctxt'))
    if entry is None:
        raise SystemExit(f'Missing PO row {i}: {row["msgid"]!r} / {row.get("msgctxt")!r}')
    old=entry.msgstr
    note='Radgranskad mot aktuell POT och källkod; ingen tydlig kvalitetsbrist.'
    if i in fixes:
        value,note=fixes[i]
        if isinstance(value,dict):
            previous=dict(entry.msgstr_plural)
            entry.msgstr_plural=value
            row['reviewed_msgstr']=''
            row['reviewed_msgstr_plural']=value
            if previous!=value:
                changes.append({'row':i,'msgid':row['msgid'],'old_plural':previous,'new_plural':value,'note':note})
        else:
            entry.msgstr=value
            row['reviewed_msgstr']=value
            row['reviewed_msgstr_plural']=row.get('previous_msgstr_plural',{})
            if old!=value:
                changes.append({'row':i,'msgid':row['msgid'],'old':old,'new':value,'note':note})
    else:
        row['reviewed_msgstr']=entry.msgstr
        row['reviewed_msgstr_plural']=dict(entry.msgstr_plural)
    row['review_note']=note
    row['reviewed']=True
    row['changed']=(row.get('reviewed_msgstr') or '') != (row.get('previous_msgstr') or '') or (row.get('reviewed_msgstr_plural') or {}) != (row.get('previous_msgstr_plural') or {})
# Full semantic counts vs starting baseline; preserve all entries not touched in this batch.
po.save(str(po_path))
review_path.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(base/'review-2026-12-07/review-changes-part-011.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('batch rows 1001–1047:',47,'changed in batch:',len(changes),'reviewed total:',sum(bool(r.get('reviewed')) for r in rows),'changed total:',sum(bool(r.get('changed')) for r in rows))
