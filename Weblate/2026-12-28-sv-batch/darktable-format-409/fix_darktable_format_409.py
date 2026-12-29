import polib,collections,re
p=polib.pofile('darktable-context-396.po')
changes={
 'type a date in the form:':'Skriv ett datum i formatet YYYY:MM:DD[ hh:mm:ss[.sss]] om du vill ersätta aktuellt datum och klockslag när variablerna expanderas:\n$(YEAR), $(MONTH), $(DAY), $(HOUR), $(MINUTE), $(SECONDS), $(MSEC).\nLämna annars fältet tomt.',
 'increase or decrease the spatial size of images groups on the map.':'Öka eller minska bildgruppernas utbredning på kartan. Det kan påverka beräkningstiden.',
 'if enabled, a rename prompt will be present':'Om alternativet är aktiverat får du en fråga om namn för varje ny modulinstans, även när du duplicerar en befintlig.',
 'cycle through graph views.':'Växla mellan grafvyerna.\nVänsterklick: växla framåt.\nHögerklick: växla bakåt.\nDubbelklick: återgå till utseendevyn.',
 'control target color of the patches':'Styr målfärgen för färgrutorna.\nRelativ – målfärgen beräknas utifrån färgrutans ursprungliga färg.\nAbsolut – målfärgen är ett absolut Lab-värde.',
 'define a target chromaticity (hue and chroma)':'Definiera en målkoordinat för kromaticitet (färgton och kroma) för ett visst område av bilden, kontrollprovet. Matcha sedan samma kromaticitet i andra bilder. Kontrollprovet kan vara en viktig del av motivet eller en stillastående, jämnt belyst yta i bildserien.'
}
seen=set()
for e in p:
 for prefix,sv in changes.items():
  if e.msgid.startswith(prefix):
   assert prefix not in seen;seen.add(prefix);e.msgstr=sv
assert seen==set(changes)
p.save('darktable-context-409.po')
