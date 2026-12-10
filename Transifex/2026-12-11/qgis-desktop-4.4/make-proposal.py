import gzip,json
from pathlib import Path
D=Path(__file__).parent
with gzip.open(D/'live-rows.json.gz','rt',encoding='utf-8') as f:rows=json.load(f)
empty=[r for r in rows if not r['target']]
translations=[
'Öppna modell',
'Det gick inte att läsa in den valda modellen.\nSe loggen för mer information.',
'Det går inte att starta QGIS i icke-interaktivt läge.\nMeddelandet visas troligen eftersom miljövariabeln DISPLAY eller WAYLAND_DISPLAY inte är angiven.\n',
'Det gick inte att läsa in modellen %1.',
'HTML-objekten kan inte återges eftersom den här QGIS-installationen har byggts utan stöd för WebEngine eller PDF4Qt. Objekten kommer därför att saknas i exporten.',
"Arcade-uttrycket valueExpression '%1' kunde inte omvandlas till ett QGIS-uttryck: '%2'",
'Det gick inte att spara stilen i databasen!\n\n',
'Det gick inte att läsa in den valda modellen.\nSe loggen för mer information.',
'Återgivning av HTML kräver en QGIS-version som byggts med stöd för biblioteket PDF4Qt.',
'Rensa listan…',
'Ny från mall',
'OpenGL stöds inte',
'Det gick inte att skapa någon OpenGL-kontext. Grafikdrivrutinen saknar stöd för OpenGL.',
'3D-vyn är inte tillgänglig.',
'Öppna katalog',
'Stilen sparas som standardstil för utdatalagret.',
'Spara källagrets aktuella stil i databasen',
"Det gick inte att hitta profilkällan med id:t '%1' i registret. Hoppar över…",
"'LineString (-1 -1, 4 0, 4 2, 0 2, -1 -1)' {0.70710678 0.70710678, 0 0, 1 0, 1 1,?} {1 1)?}",
'Domän: %1',
"Det gick inte att hitta profilkällan med id:t '%1' i registret. Hoppar över…",
'Återger HTML',
'HTML-återgivning är inte tillgänglig!',
'Objektet kan inte återges eftersom den här QGIS-installationen har byggts utan stöd för WebEngine eller PDF4Qt.',
'Återgivning av HTML kräver en QGIS-version som byggts med stöd för WebEngine och PDF4Qt.',
'Den här modellen skapades med en senare version av QGIS (%1). Det går inte att garantera att modellfilen är intakt.',
'Aktuella hämtningar',
'Öppna katalog',
'FEL: Det gick inte att spara ändringarna eftersom kontrollerna misslyckades.',
'Det gick inte att läsa in HTML.',
'Det gick inte att köra initieringskoden i JavaScript.',
'Det gick inte att skriva ut HTML till PDF.',
'Det gick inte att läsa in JSON-inställningarna.',
'Okänt fel',
'Verktyget qgis_html_to_pdf hittades inte.',
'Det gick inte att skriva inställningarna till en tillfällig fil.',
'Det gick inte att skriva HTML till en tillfällig fil.',
'Den genererade PDF-filen innehåller inga sidor.',
]
assert len(empty)==len(translations)==38
out=[]
for r,t in zip(empty,translations):out.append({**r,'before':r['target'],'target':t})
(D/'review-proposal.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Proposal rows:',len(out))
for x in out:print(json.dumps({'source':x['source'],'target':x['target']},ensure_ascii=False))
