import polib,re,collections,json
p=polib.pofile('darktable-context-409.po')
changes={
'if enabled, scrolling the lighttable': 'När alternativet är aktiverat rullar ljusbordet ett antal pixlar i taget, som med en pekplatta.\nNär det är avaktiverat rullar ljusbordet hela rader med miniatyrbilder, som med ett scrollhjul.',
'if enabled, the zoom level': 'När alternativet är aktiverat växlar ett klick med musens mittenknapp mellan 100 %, 200 % och anpassning till bildytan. När det är avaktiverat växlar klicket mellan anpassning till bildytan och 100 %, och Ctrl-tangenten kan användas för att styra zoomnivån.',
'compute the target by taking the channel mixing': 'Beräkna målet med hänsyn till kanalblandningen.\nNär alternativet är avaktiverat används endast CAT.',
'when enabled (default), a new shape starts': 'När alternativet är aktiverat (standard) får en ny form den opacitet som senast användes för en form. En ändring av opaciteten gäller då även för de former du lägger till efteråt.\nNär alternativet är avaktiverat får en ny form alltid 100 % opacitet.',
"when enabled (default), a parametric element's color picker": 'När alternativet är aktiverat (standard) utgår färgväljaren för ett parametriskt element från det område som senast valdes i modulen och ställer genast in intervallet efter det. Välj ett område för en kanal och klicka sedan på färgväljaren för nästa kanal för att ställa in dess intervall från samma område.\nDra på bilden för att välja ett annat område.\nDet första valet i en modul kräver fortfarande att du drar ut ett område på bilden.\nNär alternativet är avaktiverat kräver varje val att du drar ut ett område på bilden.',
'when using the mouse scroll wheel to change mask parameters': 'När du använder musens scrollhjul för att ändra maskparametrar kan du scrolla nedåt för att öka maskstorleken, övertoningens storlek, opaciteten, penselns hårdhet och gradientens krökning.\nNär alternativet är avaktiverat (standard) ökar du dessa värden genom att scrolla uppåt.',
'color calibration: the sum of the gray channel parameters': 'Färgkalibrering: summan av parametrarna för gråkanalen är noll. Normalisering avaktiveras.',
'adapt denoising according to the': 'Anpassa brusreduceringen efter vitbalansens koefficienter.\nAktivera detta i den första instansen för bättre brusreducering.\nAvaktivera det om en tidigare instans har använts med ett färgblandningsläge.',
'decide which reconstruction strategy to favor,\ninpainting': 'Välj vilken rekonstruktionsstrategi som ska prioriteras, att fylla i en mjuk färggradient eller att försöka återställa detaljer i texturen.\n0 % ger en jämn blandning av båda alternativen.\nÖka värdet om minst en RGB-kanal inte är klippt.\nMinska värdet om alla RGB-kanaler är klippta över stora områden.',
'decide which reconstruction strategy to favor,\nblooming': 'Välj vilken rekonstruktionsstrategi som ska prioriteras, att låta högdagrarna få en glöd som på film eller att försöka återställa skarpa detaljer.\n0 % ger en jämn blandning av båda alternativen.\nÖka värdet om du vill ha fler detaljer.\nMinska det om du vill ha mer oskärpa.',
'decide which reconstruction strategy to favor,\nrecovering': 'Välj vilken rekonstruktionsstrategi som ska prioriteras, att återställa monokromatiska högdagrar eller att försöka återställa färgade högdagrar.\n0 % ger en jämn blandning av båda alternativen.\nÖka värdet om du vill ha mer färg.\nMinska det om du ser magenta eller högdagrar utanför färgomfånget.',
'tethering and importing is disabled for this camera': 'Kamerastyrning och import är avaktiverade för den här kameran.',
'clipping threshold for the white point.': 'Tröskel för klippning vid vitpunkten.\n100 % motsvarar mediets högsta luminans.',
'error - cube LUT lines number': 'Fel – antalet rader i cube-LUT-filen är %d, men ska vara %d',
'not enough structure for automatic correction': 'För få strukturer för automatisk korrigering\nMinst %d linjer krävs i varje relevant riktning',
}
seen=set(); delta=polib.POFile();delta.metadata=p.metadata.copy(); log=[]
for e in p:
 for prefix,t in changes.items():
  if e.msgid.startswith(prefix):
   assert prefix not in seen;seen.add(prefix)
   assert collections.Counter(re.findall(r'%(?:\d+\$)?[a-zA-Z]',e.msgid))==collections.Counter(re.findall(r'%(?:\d+\$)?[a-zA-Z]',t)),e.msgid
   log.append({'source':e.msgid,'before':e.msgstr,'after':t})
   e.msgstr=t
   delta.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
assert seen==set(changes),set(changes)-seen
p.save('darktable-context-416.po');delta.save('darktable-delta-416.po')
json.dump(log,open('darktable-semantic-416.json','w'),ensure_ascii=False,indent=2)
print('Korrigerade',len(log))
