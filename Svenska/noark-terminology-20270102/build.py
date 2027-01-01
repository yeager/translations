from pathlib import Path
import polib,json,csv
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'noark-modal-review-20270102/baseline.po'))
terms=[
 ('arkiv','arkiv'),('arkivdel','arkivdel'),('underarkiv','underarkiv'),
 ('klassifikasjonssystem','klassificeringssystem'),('klasse','klass'),('mappe','mapp'),
 ('saksmappe','ärendemapp'),('registrering','registrering'),('journalpost','journalpost'),
 ('dokumentbeskrivelse','dokumentbeskrivning'),('dokumentobjekt','dokumentobjekt'),
 ('journalføring','journalföring'),('arkivering','arkivering'),('arkivskaper','arkivbildare'),
 ('arkivuttrekk','arkivuttag'),('arkivperiode','arkivperiod'),('periodisering','periodisering'),
 ('kassasjon','kassation'),('skjerming','avskärmning'),('gradering','gradering'),
 ('kryssreferanse','korsreferens'),('metadata','metadata'),('journalhode','journalhuvud'),
 ('dokumentasjon','dokumentation'),('tilgang','åtkomst'),('tilgangskontroll','åtkomstkontroll'),
 ('bevaring','bevarande'),('deponering','deponering'),('merknad','anmärkning'),
 ('rolle','roll'),('dokumentflyt','dokumentflöde'),('journalenhet','journalenhet'),
]
rows=[]
for no,sv in terms:
 matches=[e for e in po if no.casefold() in e.msgid.casefold() and sv.casefold() in e.msgstr.casefold()]
 rows.append(dict(nb=no,sv=sv,paired_entries=len(matches),example=matches[0].msgid if matches else ''))
with (p/'terms.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['nb','sv','paired_entries']);w.writerows((r['nb'],r['sv'],r['paired_entries']) for r in rows)
(p/'evidence.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('Terms',len(rows),'without paired evidence',[(r['nb'],r['sv']) for r in rows if not r['paired_entries']])
