import json, pathlib
from polib import POFile, POEntry
p=pathlib.Path(__file__).parent
seen=set()
for i in range(1,19):
    data=json.load(open(p/f'batch-{i:03}.json'))
    rows=data.get('changes',[]) if isinstance(data,dict) else data
    for row in rows:
        rid=row.get('resource_string_id') or (row.get('id','').rsplit(':l:',1)[0] if row.get('id') else None)
        if rid: seen.add(rid)
live=json.load(open(p/'after-batch-018-live.json'))['rows']
selected=[r for r in live if r['resource_string_id'] not in seen][:60]
translations={
868:'Bildfiler (*.png *.jpg)',
870:'Export av rasterbilder/SVG',
872:'Min. latitud/longitud',
873:'Max. latitud/longitud',
906:'Användarnamn:',
913:'Redigerare för kartstilar',
918:'Proportionell tjocklek',
919:'Fast tjocklek',
924:'Välj tagg',
925:'meter/pixel',
926:'Synlig till',
927:'Synlig från skala',
929:'Streckad',
930:'Av',
933:'Gräns',
936:'Finjustering',
942:'Etiketttagg',
943:'Gloria',
949:'Ingen giltig geotagg',
954:'Hämta information från streckkod (Walking Papers)',
956:'Gör detta för alla aktuella foton.',
958:'Namn på utdatafilen',
959:'Namnlös',
962:'Bildfiler (*.png *.jpg)',
966:'Låg/hög opacitet',
967:'Använd interaktion med en enda musknapp',
968:'Använd anpassad Qt-stil',
970:'Relationer kan väljas när de är dolda',
}
notes={
868:'Pluralform och ursprunglig filtjurnotation bibehålls.',870:'Svensk exportetikett; raster- och SVG-format bevaras.',872:'Normaliserad svensk förkortning och utskrivna koordinatnamn.',873:'Normaliserad svensk förkortning och utskrivna koordinatnamn.',906:'User avser inloggningsnamn i serverwidgeten.',913:'Kartstil är projektets etablerade term; plural syftar på redigerarens funktion.',918:'Rättade stavfel i proportionell.',919:'Svensk meningsform och idiomatisk term.',924:'Knapplabeln beskriver val av OSM-tagg.',925:'Pixel är etablerad svensk fackterm; rättade felaktig översättning bildpunkter.',926:'Kort gränsvärde för synlighet i skalinställningar.',927:'Kort egenskapsetikett för synlighetsgräns.',930:'Svensk versalisering av värdet.',933:'Boundary i stilinställning översätts som gräns.',936:'Neutral svensk term för touchup-inställning.',942:'Sammansatt ord skrivs ihop.',943:'Grafisk effekt runt kartetikett; använd svensk grafisk term.',954:'Utvecklade info till information; behöll produktnamnet Walking Papers.',956:'Mer idiomatisk instruktion och svensk punkt.',958:'Tydligare och idiomatisk filnamnsetikett.',959:'Svensk versalisering.',966:'Kort och naturlig inställningsetikett.',967:'Tydligare beskrivning av enknappsläget.',968:'Anpassad är etablerad svensk UI-term.',970:'Fullständig och idiomatisk svensk statusetikett.'}
for row in selected:
    n=row['appearance_order']
    row['reviewed_original_target']=row['target']
    row['target']=translations.get(n,row['target'])
    row['changed']=row['target']!=row['reviewed_original_target']
    row['review_note']=notes.get(n,'Radgranskad mot källtext och Qt-kontext; befintlig formulering bedömdes korrekt.')
data={'batch':19,'rows':selected,'line_reviewed':len(selected),'changed_count':sum(x['changed'] for x in selected)}
(p/'batch-019.json').write_text(json.dumps(selected,ensure_ascii=False,indent=2)+'\n')
(p/'batch-019-targets.txt').write_text('\n'.join(x['target'] for x in selected)+'\n')
po=POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for j,x in enumerate(selected,1): po.append(POEntry(msgctxt=f"{x['context']}#{j}",msgid=x['source'],msgstr=x['target']))
po.save(str(p/'batch-019-review.po'))
print(json.dumps(data,ensure_ascii=False))
