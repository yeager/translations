import json,re,polib,copy
from pathlib import Path
root=Path('/tmp/stellarium-core-work-20261211/batch-002')
api=Path('/tmp/translations-stellarium-clean/Transifex/2026-12-11/stellarium/live-rows.json')
rows=json.load(open(api))
core=[r for r in rows if r['resource_id'].endswith('po-stellarium-stellarium-pot--master') and r['reviewed'] is False]
exclude=re.compile(r'constellation|asterism|zodiac|sky ?culture|nakshatra|lunar station|tibetan',re.I)
eligible=[]
for r in core:
 text=' '.join([r.get('context',''),r.get('key',''),*(r.get('source_forms') or {}).values()])
 if not exclude.search(text) and r.get('context')=='SIMBAD object type': eligible.append(r)
eligible.sort(key=lambda r:r['translation_id'])
chosen=eligible[:30]
assert len(chosen)==30
translations={
 'Cluster of Stars':'Stjärnhop',
 'Proto Cluster of Galaxies':'Protokluster av galaxer',
 'Optical Source':'Optisk källa',
 'HI (21cm) Source':'H I-källa (21 cm)',
 'BL Lac':'BL Lac',
 'Gravitationally Lensed Image of a Galaxy':'Gravitationslinsad bild av en galax',
 'Massive Star':'Massiv stjärna',
 'Open Cluster':'Öppen stjärnhop',
 'Galaxy towards a Group of Galaxies':'Galax i riktning mot en galaxgrupp',
 'Seyfert 1 Galaxy':'Seyfert 1-galax',
 'T Tauri Star':'T Tauri-stjärna',
 'BY Dra Variable':'BY Dra-variabel',
 'Blue Supergiant':'Blå superjätte',
 'CH Star':'CH-stjärna',
 'Interacting Galaxies':'Interagerande galaxer',
 'Barium Star':'Bariumstjärna',
 'Blazar':'Blazar',
 'Group of Galaxies':'Galaxgrupp',
 'Wolf-Rayet':'Wolf–Rayet-stjärna',
 'Stellar Stream':'Stjärnström',
 'Compact Group of Galaxies':'Kompakt galaxgrupp',
 'Blue Straggler':'Blå eftersläntrare',
 'S Star':'S-stjärna',
 'Variable source':'Variabel källa',
 'Asymptotic Giant Branch Star':'AGB-stjärna',
 'Galaxy':'Galax',
 'Post-AGB Star':'Post-AGB-stjärna',
 'Star Forming Region':'Stjärnbildningsregion',
 'High-velocity Cloud':'Höghastighetsmoln',
 'Red Supergiant':'Röd superjätte',
}
review=[]
for r in chosen:
 src=r['key']; old=(r.get('target_forms') or {}).get('other',''); target=translations[src]
 review.append({'translation_id':r['translation_id'],'resource_id':r['resource_id'],'source':src,'context':r.get('context',''),'old_target':old,'target':target,'reviewed':True,'references':[],'review_note':'SIMBAD taxonomy label checked against Swedish astronomy terminology and local Stellarium source.'})
assert set(x['source'] for x in review)==set(translations)
(root/'candidates.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
# Export focused PO with exact source msgid/context/references from full current PO export.
full=polib.pofile('/tmp/stellarium-core-work-20261211/stellarium-core-after-upload.sv.po')
out=polib.POFile(); out.metadata=full.metadata.copy()
out.metadata.update({'PO-Revision-Date':'2026-12-11 23:30+0100','Last-Translator':'Swedish localization review','Language':'sv','X-Generator':'Stellarium Swedish review'})
for r in review:
 matches=[e for e in full if e.msgid==r['source'] and e.msgctxt==r['context']]
 assert len(matches)==1,(r['source'],len(matches))
 e=copy.deepcopy(matches[0]); e.msgstr=r['target']; e.flags=[f for f in e.flags if f!='fuzzy']; out.append(e)
out.save(str(root/'stellarium-core-review-batch-002.sv.po'))
summary={'candidate_count':len(review),'changed':sum(r['old_target']!=r['target'] for r in review),'eligible_simbad':len(eligible),'filtered_constellation_or_skyculture_or_zodiac_or_nakshatra':sum(bool(exclude.search(' '.join([r.get('context',''),r.get('key',''),*(r.get('source_forms') or {}).values()]))) for r in core)}
(root/'summary-preupload.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print(json.dumps(summary,ensure_ascii=False))
