import json, polib, re
from pathlib import Path
base=Path(__file__).parent
rows=json.loads((base/'live-rows.json').read_text())
old=polib.pofile('github-sync/translations/Transifex/pcsx-redux/pcsx-redux-sv-reviewed-20261028.po')
known={e.msgid for e in old if e.msgid}
new=[r for r in rows if r['source_forms'].get('other') not in known]
fixes={
 'Keeps GPUSTAT bit 26 (ready for a command) clear\nfor each primitive\'s measured drawing time, instead\nof the GPU finishing every draw at once. Some games\nneed it, such as Hot Wheels Turbo Racing. It can\nchange the timing of other games.': 'Håller bit 26 i GPUSTAT (redo för ett kommando) nollställd\nunder den uppmätta rittiden för varje primitiv, i stället för att\nGPU:n slutför varje ritoperation direkt. Vissa spel,\nsom Hot Wheels Turbo Racing, behöver det. Det kan\npåverka tidsförloppet i andra spel.',
 'Results were scanned as {}, and Next keeps using that type. The Value type above applies to the next New scan.': 'Sökningen gjordes som {}, och Nästa fortsätter att använda samma typ. Värdetypen ovan används nästa gång du startar en ny sökning.',
 'Select Pocketstation BIOS': 'Välj PocketStation-BIOS',
 'Exported {} bytes.': 'Exporterade {} byte.',
 'underflow': 'stackunderflöde'
}
review=[]
for r in new:
 src=r['source_forms'].get('other',''); before=r['target_forms'].get('other',''); after=fixes.get(src,before)
 r['reviewed_from_backup']=False
 r['review_decision']='ändras' if before!=after else 'behålls'
 r['reviewed_target']=after
 if before!=after:
  r['review_note']='Ändrad efter kontroll av betydelse, svensk idiomatik, terminologi och formatering.'
 else:
  r['review_note']='Radgranskad mot aktuell engelska källa; betydelse, svenska, tekniska termer, platshållare och formatering kontrollerade.'
 r['target_forms']={'other':after}
 review.append(r)
# full live snapshot incorporates corrected review targets
review_by={r['source_id']:r for r in review}
for r in rows:
 if r['source_id'] in review_by: r['target_forms']=review_by[r['source_id']]['target_forms']
(base/'line-review-new-207.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(base/'live-rows-reviewed.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# PO with adequate standard header
po=polib.POFile(); po.metadata={'Project-Id-Version':'PCSX-Redux','PO-Revision-Date':'2026-12-19 00:00+0000','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in review:
 po.append(polib.POEntry(msgid=r['source_forms'].get('other',''),msgstr=r['reviewed_target'],occurrences=[(r.get('context',''),str(r['appearance_order']))]))
po.save(str(base/'new-since-backup.sv.po'))
(base/'new-since-backup.targets.txt').write_text('\n'.join(r['reviewed_target'] for r in review)+'\n')
(base/'new-since-backup-source-target.tsv').write_text('\n'.join(r['source_forms'].get('other','').replace('\t',' ')+'\t'+r['reviewed_target'].replace('\t',' ') for r in review)+'\n')
print('reviewed',len(review),'changed',sum(x['review_decision']=='ändras' for x in review))
for r in review:
 if r['review_decision']=='ändras':print(r['source_id'],repr(r['source_forms']['other']),repr(r['target_forms']['other']))
