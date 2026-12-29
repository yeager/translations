import polib,json
p=polib.pofile('darktable-context-416.po')
d=polib.pofile('darktable-delta-416.po')
layouts={
'when enabled (default), a new shape':'När alternativet är aktiverat (standard) får en ny form den opacitet|som senast användes för en form. En ändring av opaciteten gäller då|även för de former du lägger till efteråt.|När det är avaktiverat får en ny form alltid 100 % opacitet.',
"when enabled (default), a parametric element's color picker":'När alternativet är aktiverat (standard) utgår färgväljaren för ett parametriskt|element från det område som senast valdes i modulen och ställer genast in|intervallet efter det: välj ett område för en kanal och klicka sedan på|färgväljaren för nästa kanal för att ställa in dess intervall|från samma område.|Dra på bilden för att välja ett annat område.|Det första valet i en modul kräver fortfarande att du drar ut ett område på bilden.|När alternativet är avaktiverat kräver varje val att du drar ut ett område på bilden.',
'when using the mouse scroll wheel to change mask parameters':'När du använder musens scrollhjul för att ändra maskparametrar,|rulla nedåt för att öka maskstorleken, övertoningens storlek, opaciteten,|penselns hårdhet och gradientens krökning.|När alternativet är avaktiverat (standard) ökar du dessa värden genom att rulla uppåt.',
'adapt denoising according to the':'Anpassa brusreduceringen efter|vitbalansens koefficienter.|Aktivera detta i den första instansen|för bättre brusreducering.|Avaktivera det om en tidigare instans|har använts med ett färgblandningsläge.',
'decide which reconstruction strategy to favor,\ninpainting':'Välj vilken rekonstruktionsstrategi som ska prioriteras,|att fylla i en mjuk färggradient|eller att försöka återställa detaljer i texturen.|0 % ger en jämn blandning av båda alternativen.|Öka värdet om minst en RGB-kanal inte är klippt.|Minska värdet om alla RGB-kanaler är klippta över stora områden.',
'decide which reconstruction strategy to favor,\nblooming':'Välj vilken rekonstruktionsstrategi som ska prioriteras,|att låta högdagrarna få en glöd som på film|eller att försöka återställa skarpa detaljer.|0 % ger en jämn blandning av båda alternativen.|Öka värdet om du vill ha fler detaljer.|Minska det om du vill ha mer oskärpa.',
'decide which reconstruction strategy to favor,\nrecovering':'Välj vilken rekonstruktionsstrategi som ska prioriteras,|att återställa monokromatiska högdagrar|eller att försöka återställa färgade högdagrar.|0 % ger en jämn blandning av båda alternativen.|Öka värdet om du vill ha mer färg.|Minska det om du ser magenta eller högdagrar utanför färgomfånget.'
}
for prefix,t in layouts.items():
 e=next(e for e in p if e.msgid.startswith(prefix)); z=next(z for z in d if z.msgid==e.msgid and z.msgctxt==e.msgctxt)
 t=t.replace('|','\n');assert t.count('\n')==e.msgid.count('\n'),(prefix,t.count('\n'),e.msgid.count('\n'))
 e.msgstr=z.msgstr=t
p.save('darktable-context-416.po');d.save('darktable-delta-416.po')
f='darktable-semantic-416.json';log=json.load(open(f))
for x in log:
 matches=[e for e in d if e.msgid==x['source']]
 if matches:x['after']=matches[0].msgstr
json.dump(log,open(f,'w'),ensure_ascii=False,indent=2)
