import json
from pathlib import Path
P=Path('.');rows=[r for r in json.loads((P/'live-rows.json').read_text()) if r['resource'].endswith(':admin-manual')][1000:1050]
T={
1011:'Portnummer för demoservern',
1012:'Brandväggsundantag',
1014:'Windows-brandvägg',
1015:'localhost',
1022:'Text under datorns miniatyrbild',
1023:'Aktuell plats',
1030:'Fäll ut platser',
1034:'Behöriga användargrupper',
1036:'Användarprofilkatalog',
1038:'Temporära filer',
1045:'Versionsinformation',
1046:'Det här kapitlet beskriver ändringar i olika versioner av Veyon. Läs igenom informationen noggrant innan du uppgraderar från en äldre version. Om konfigurationen inte migreras korrekt kan äldre inställningar i en nyare Veyon-version i värsta fall orsaka säkerhetsproblem, till exempel felaktiga åtkomstregler.',
1047:'`Versionsinformationen för de olika utgåvorna finns på sidan med <https://github.com/veyon/veyon/releases>`_ `Veyon-versioner <https://github.com/veyon/veyon/releases>`_.',
1049:'Ändringar i Veyon och dess insticksmoduler kan innebära att konfigurationsnycklar och värden ändras mellan versionsserier. Veyon kan vanligtvis läsa äldre nycklar och värden och migrera dem automatiskt medan programmet körs. Därför fortsätter Veyon normalt att fungera efter att programvaran har uppgraderats. Vi rekommenderar ändå att du alltid uppgraderar Veyon-konfigurationen som är sparad i systemet. Det kan göras på två sätt:',
1050:'Öppna Veyon Configurator och klicka på :guilabel:`Tillämpa` för att spara konfigurationen som migrerats under körning och tillämpa den permanent.'
}
# Fix link markup precisely after building English description anchor text.
T[1047]='`Versionsinformationen för de olika utgåvorna finns på sidan med Veyon-versioner <https://github.com/veyon/veyon/releases>`_.'
proposals=[]
for j,text in T.items():
 r=rows[j-1001];proposals.append({'row':j,'translation_id':r['translation_id'],'resource':r['resource'],'source':r['source_forms'],'old':r['target_forms'],'target':text,'basis':'Manual row-by-row review of Veyon terminology and upgrade notes; preserve the localhost host token and UI meaning.'})
(P/'review-batch-042.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-042-input.txt').write_text('\n'.join(x['target'] for x in proposals)+'\n');print('proposals',len(proposals))
