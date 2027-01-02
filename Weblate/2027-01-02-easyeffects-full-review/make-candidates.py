import polib,json
from pathlib import Path
changes={
'main':{
60:'Korrigeringsstyrka',
61:'Viktning mot aktuell ton',
112:'Förstärkningsläge',
114:'Förstärkningsmängd',
147:'Förhandsanalys',
155:'Förmixning',
157:'Ingång till länk',
173:'Namn på kombinerat impulssvar',
220:'Minskning av bitdjup',
228:'Minskning',
240:'Beräkna medelvärdet av den vänstra och den högra ingångssignalen och bearbeta det med en enda DPDFNet-instans i stället för två. Det kan minska processorbelastningen avsevärt för monomikrofoner. Båda utgångskanalerna får samma ljud och stereoseparationen går förlorad.',
246:'Betavärde för efterfiltret',
276:None,
379:'Överstigande',
427:'Verklig toppnivå',
428:'Toppnivå för samplingar',
468:'Utjämning',
520:'Slutfrekvens',
535:'Reaktionstider',
816:'Taldetektering',
874:'Ljudstyrkekompensation för basen',
889:'Nivåmaximerare',
},
'changelog':{
2:'Easy Effects är ett avancerat verktyg för ljudbearbetning. Det innehåller bland annat en equalizer, en begränsare, en kompressor och ett verktyg för efterklang. Dessutom finns en inbyggd spektrumanalysator.',
12:'Förinställningar från användargemenskapen har införts. Du kan installera paket med flera Easy Effects-förinställningar och importera och tillämpa dem i programmet. Volontärer underhåller och distribuerar paketen. Du hittar dem i paketförråden för din favoritdistribution.',
21:'För att förinställningarna från användargemenskapen ska distribueras korrekt uppmanas paketansvariga att läsa och följa riktlinjerna som länkas i README för EasyEffects huvudgren.',
49:'Mapparna för Easy Effects under /etc är föråldrade och förinställningar där läses inte längre in. För närvarande läses bara lokala förinställningar under ~/.config/easyeffects automatiskt in i förinställningsmenyn. Framöver ska vi införa ett nytt system för att installera, hantera och importera förinställningar från användargemenskapen.',
54:'Ett nytt insticksprogram för nivåmätning baserat på libebur128 har lagts till.',
75:'Ett nytt Speech Processor-insticksprogram baserat på Speex-biblioteket har lagts till. Utöver brusdämpning kan det detektera röstaktivitet. Det är ett bra alternativ när rnnoise-biblioteket inte fungerar väl.',
78:'Programnamnet har ändrats till Easy Effects för att följa namnreglerna i GNOME:s riktlinjer för användargränssnitt.',
82:'Reglage för obearbetad och bearbetad signal har lagts till i Stereo Tools.',
121:'Korsmatningsfiltret ska hantera dynamiska ändringar av fördröjningen i PipeWire bättre. Volymnivån ska inte längre hoppa i dessa situationer.',
158:'När ett program tas bort från spärrlistan återställs dess tidigare aktiveringsläge.',
}
}
log=[]
for name,edits in changes.items():
 p=polib.pofile(name+'.po')
 for i,v in edits.items():
  if v is None or p[i].msgstr==v:continue
  log.append({'file':name,'source':p[i].msgid,'old':p[i].msgstr,'new':v})
  p[i].msgstr=v
 p.save(name+'-candidate.po')
Path('changes.json').write_text(json.dumps(log,ensure_ascii=False,indent=2))
