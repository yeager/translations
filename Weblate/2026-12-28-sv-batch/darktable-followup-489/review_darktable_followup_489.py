import json,re,polib,collections
from pathlib import Path
b=Path(__file__).parent;o=b/'darktable-followup-489';o.mkdir(exist_ok=True)
p=polib.pofile(str(b/'darktable-language-481/darktable-sv.po'))
fix={
482:'Minska mättnaden och mörka ned röda pupiller i blixtbilder. Lägg vid behov till masker för att begränsa effekten.',
2128:'uttoningskanten som nästa nod på den här banan börjar med',
2146:'banor',2249:'lägg till bana',2250:'lägg till flera banor',
2431:'objektet kunde inte lagras i sidofilen och sparas därför som banor',
2443:'<b>lägg till</b>: klick, <b>dra ifrån</b>: skift+klick, <b>rensa</b>: ctrl+skift+klick / <b>tillämpa som banor</b>',
2451:'[BANANS skapande] lägg till en jämn nod',2452:'[BANANS skapande] lägg till en skarp nod',
2453:'[BANANS skapande] avsluta skapandet av banan',
2454:'[BANA på nod] växla mellan jämn och skarp nod',
2455:'[BANA på nod] ta bort noden',2456:'[BANA på uttoningskant] återställ krökningen',
2457:'[BANA på segment] lägg till nod',
2458:'[BANA] rotera formen (endast källan vid kloning)',
2459:'[BANA] rotera form och källa tillsammans',
2460:'[BANA] väx eller krymp',2461:'[BANA] ändra storlek',
2462:'[BANA] ändra uttoningskant',2463:'[BANA] ändra opacitet',2464:'bana nr %d',
2466:'<b>lägg till nod</b>: klick, <b>lägg till skarp nod</b>: ctrl+klick / <b>avsluta banan</b>: högerklick',
2469:'<b>flytta segment</b>: dra, <b>lägg till nod</b>: skift+klick / <b>ta bort bana</b>: högerklick',
2627:'$(VERSION.IF_MULTI) - samma som $(VERSION) men en tom sträng om det bara finns en version',
3684:'scenrefererad standard',3848:'rörelsebanans orientering',
3850:'välj vilken del av banan som ska användas, / vilket gör det möjligt att göra banan asymmetrisk',
4623:'tillämpa en vytransformering som förbereder det scenrefererade arbetsflödet / för visning på SDR-skärmar och för pappersutskrifter',
6065:'visningsnamn',6666:'falskfärg',
}
# Retain the full multiline tooltips and their formatting.
for i in [2443,2466,2469,3850,4623]:
 t=p[i].msgstr
 t=t.replace('tillämpa som slingor','tillämpa som banor').replace('avsluta slinga','avsluta bana').replace('ta bort slinga','ta bort bana')
 t=t.replace('slingans','banans').replace('scen-tillämpade','scenrefererade')
 t=t.replace('städning','rensning').replace('avklippning undviks på icke-destruktiva sätt','klippning undviks på ett icke-destruktivt sätt')
 fix[i]=t
def tokens(s):
 return collections.Counter(re.findall(r'\$\([^)]+\)|%(?:\d+\$)?[-+#0 .\d]*[a-zA-Z%]|</?\w+>',s))
changes=[]
for i,new in fix.items():
 e=p[i];old=e.msgstr
 assert tokens(old)==tokens(new),(i,tokens(old),tokens(new))
 if old!=new:
  e.msgstr=new;changes.append(dict(index=i,source=e.msgid,before=old,after=new))
p.save(str(o/'darktable-sv.po'))
(o/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
