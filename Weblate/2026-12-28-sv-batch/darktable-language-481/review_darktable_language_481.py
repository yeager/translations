import json,re,polib
from pathlib import Path
b=Path(__file__).parent;o=b/'darktable-language-481';o.mkdir(exist_ok=True)
rows=[json.loads(l) for l in (b/'aligned-candidates-468/darktable--darktable-ui.jsonl').open()]
po=polib.pofile(str(b/'darktable-context-468.po'))
assert len(po)==len(rows)
lookup={(e.msgctxt or '',e.msgid):e for e in po}
ordered=[lookup[(r['context'],r['source'][0])] for r in rows]
for e,r in zip(ordered,rows):
 if isinstance(r['candidate'],dict):e.msgstr_plural={int(k):v for k,v in r['candidate'].items()}
 else:e.msgstr=r['candidate']
fix={
17:'endast stora poster',24:'visningsnamn',36:'ignorera bilder som inte är raw-filer',
37:'om aktiverat tillåts endast import av raw-filer. andra bilder visas inte i dialogrutan och importeras inte.',
78:'% av banans storlek',81:'färger i falsk färgskala',98:'miniatyrbild',
101:'det finns tre val: miniatyrbilder, endast antalet bilder i gruppen eller inget',
149:'scenrefererad (sigmoid)',150:'scenrefererad (filmic)',151:'scenrefererad (AgX)',152:'scenrefererad (spektrafilm)',153:'visningsrefererad (äldre)',
157:'ljuskällans färg',480:'Minska mättnaden och mörka röda pupiller i blixtbilder. Lägg vid behov till masker för att begränsa effekten.',
1196:'Virtuellt ljusbord och mörkrum',1203:'Virtuellt mörkrum med en öppnad bild',1204:'Virtuellt mörkrum där en bild skärps',
1729:'bana',1734:'uppdaterade XMP-sidofiler hittades',
2034:'tillämpa som banor',2037:'krympvärdet är för högt: banan skulle försvinna',
2042:'% av banans storlek',
2691:'använd bildens metadata för att räta upp en bild i mörkrummet',
3050:'darktable - förhandsvisning i mörkrummet',
3592:'tonmappning|vytransformering|visningstransformering|kontrast|mättnad|högdagrar',
3956:'exponeringskompensation: \t%+.2f EV\nsvartförskjutning: \t%+.4f',
3981:'automatisk identifiering av vitbalans slutförd',
3991:'vitbalansen hämtades från raw-bilden',
3992:'vitbalansen hämtades från vitbalansmodulen',
3993:'automatisk identifiering av vitbalans påbörjad…',
4002:'ställ in vitbalansen enligt det identifierade området',
4614:'filmic kunde inte allokera minne för återskapande av högdagrar, kontrollera RAM-inställningarna',
4615:'filmic kunde inte allokera GPU-minne för återskapande av högdagrar',
4620:'mappning av dynamiskt omfång',
4929:'vitbalans för högdagrar',5395:'som vid fotograferingen',
5396:'ställ in vitbalansen som vid fotograferingen',5399:'ställ in vitbalansen enligt användarens ändringar',
5400:'kamerareferens',5402:'välj vitbalansinställning',5404:'finjustera kamerans vitbalansinställning',
5405:'ljuskällans temperatur i scenen',5432:'tonutjämnare',
5984:'ogiltigt format för åsidosatt datum/tid',
6038:'gå till samlingen (ljusbordet)',6639:'visa ett andra bildfönster för mörkrummet',6775:'slut på bilderna. tryck på valfri tangent för att återgå till ljusbordsläget'
}
changes=[]
def tokens(s):
 return sorted(re.findall(r'\$\([^)]+\)|%(?:\d+\$)?[-+#0 .\d]*[a-zA-Z%]|</?\w+>',s))
for i,new in sorted(fix.items()):
 e=ordered[i];old=e.msgstr
 if tokens(old)!=tokens(new):
  print('SKIPPED token mismatch',i,tokens(old),tokens(new));continue
 if old!=new:e.msgstr=new;changes.append(dict(index=i,source=e.msgid,before=old,after=new))
# For drawn mask paths, use the same noun throughout the contiguous mask editor section.
for i in range(2034,2054):
 e=ordered[i];old=e.msgstr
 new=old.replace('slingans','banans').replace('slingor','banor').replace('slinga','bana')
 if new!=old:
  assert tokens(old)==tokens(new)
  e.msgstr=new;changes.append(dict(index=i,source=e.msgid,before=old,after=new))
po.save(str(o/'darktable-sv.po'))
(o/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(po),len(changes))
