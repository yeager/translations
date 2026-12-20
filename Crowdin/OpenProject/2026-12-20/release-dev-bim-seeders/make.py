import json,yaml,re
from pathlib import Path
D=Path(__file__).parent
src={str(x['id']):x for x in json.loads((D/'source-rows.json').read_text())}
tr=dict(zip(map(str,range(1527863,1527884,2)),[
'BIM-modellerare','Modellera den första BIM-modellen',
"""# Mål

*   Modellera den första BIM-modellen
*   Skapa en BIM-modell för hela projektgruppen

# Beskrivning

*   Den första modellen tas fram utifrån insamlade kunduppgifter
*   Modellen ska följa LOD-matriserna och innehålla den information som behövs
*   ...""",
'Modellering, första cykeln',
"""# Mål

*   Skapa en grund för att utveckla den interna modellen och ge svar
*   Använda den externa modellen för att utveckla den interna modellen

# Beskrivning

*   Den externa modellen används som referens på BIM-plattformen och ligger därmed till grund för modelleringen av den interna modellen
*   ...""",
'Modellera BIM-modellen','Modellering och samordning, andra cykeln','Modellering och samordning, ... cykeln','Modellering och samordning, näst sista cykeln','Modellering och samordning, cykel n','Slutföra modellering och samordning, cykel n']))
# Translate visible prose and link labels, keeping all URL targets byte-for-byte.
labels={'(Demo) Construction project':'(Exempel) Byggprojekt','(Demo) Planning & constructing':'(Exempel) Planering och byggande','(Demo) Bim project':'(Exempel) BIM-projekt','(Demo) BCF management':'(Exempel) BCF-hantering','Members':'Medlemmar','BCF':'BCF','Work packages':'Arbetspaket','Work packages → Create':'Arbetspaket → Skapa','Gantt chart':'Gantt-schema','Project settings → Modules':'Projektinställningar → Moduler','Project settings → Modules.':'Projektinställningar → Moduler.','Boards':'Tavlor','BCF → Import.':'BCF → Importera.','User Guides':'användarhandböcker'}
replacements=[
('Checkout the demo projects to get started with some examples.','Titta på exempelprojekten för att komma igång.'),
('Planning, BIM process, BCF management, and constructing, all at a glance.','Planering, BIM-process, BCF-hantering och byggande i en överblick.'),
('Classical planning and construction management.','Traditionell planering och byggledning.'),
('BIM process and coordination.','BIM-process och samordning.'),('BCF management.','BCF-hantering.'),
('Also, you can create a blank ','Du kan också skapa ett tomt '),
('Never stop collaborating. With open source and open mind.','Fortsätt samarbeta med öppen källkod och ett öppet sinne.'),
('You can change this welcome text ','Du kan ändra den här välkomsttexten '),('[here]','[här]'),
('We are glad you joined! We suggest to try a few things to get started in OpenProject.','Vad roligt att du är med! Vi föreslår några saker du kan prova för att komma igång med OpenProject.'),
('But before you jump right into it, you should know that this exemplary project is split up into two different projects:','Det här exempelprojektet är uppdelat i två projekt:'),
('Here you will find the classical roles, some workflows and work packages for your construction project.','Här hittar du traditionella roller, arbetsflöden och arbetspaket för ditt byggprojekt.'),
('This project also offers roles, workflows and work packages but especially in the BIM context.','Projektet innehåller också roller, arbetsflöden och arbetspaket, särskilt för BIM.'),
('This demo project offers roles, workflows and work packages that are specialized for BIM.','Det här exempelprojektet innehåller roller, arbetsflöden och arbetspaket för BIM.'),
('This demo project shows BCF management functionalities.','Det här exempelprojektet visar funktionerna för BCF-hantering.'),
('_Try the following steps:_','_Prova följande steg:_'),
('_Invite new members to your project:_','_Bjud in nya medlemmar till projektet:_'),
('_View the work in your projects:_','_Visa arbetet i projekten:_'),
('_Create a new work package:_','_Skapa ett nytt arbetspaket:_'),
('_Create and update a Gantt chart:_','_Skapa och uppdatera ett Gantt-schema:_'),
('_Activate further modules:_','_Aktivera fler moduler:_'),
('_Check out the tile view to get an overview of your BCF issues:_','_Visa brickvyn för att få en överblick över dina BCF-ärenden:_'),
('_Agile working? Check out our brand new boards:_','_Arbetar du agilt? Prova våra nya tavlor:_'),
('_Working agile? Create a new board:_','_Arbetar du agilt? Skapa en ny tavla:_'),
('_Upload and view 3D-models in IFC format:_','_Ladda upp och visa 3D-modeller i IFC-format:_'),
('_Create and manage BCF issues linked directly in the IFC model:_','_Skapa och hantera BCF-ärenden som är direktlänkade i IFC-modellen:_'),
('_View the BCF files in your project:_','_Visa BCF-filerna i projektet:_'),
('_Load your BCF files:_','_Läs in dina BCF-filer:_'),
('_You love the agile approach? Create a board:_','_Gillar du agilt arbete? Skapa en tavla:_'),
('Go to [','Gå till ['),(' in the project navigation.',' i projektmenyn.'),
(' → Create.',' → Skapa.'),('Here you will find our [','Här hittar du våra ['),
('Please let us know if you have any questions or need support. Contact us:','Hör gärna av dig om du har frågor eller behöver hjälp. Kontakta oss:'),
('The project kick off initializes the start of the project in your company. Everybody being part of this project should be invited to the kick off for a first briefing.','Projektets startmöte inleder projektet på företaget. Alla som deltar i projektet bör bjudas in till en första genomgång.'),
('The project Kickoff initializes the start of the project in your company. The whole project team should be invited to the Kickoff for a first briefing.','Projektets startmöte inleder projektet på företaget. Hela projektgruppen bör bjudas in till en första genomgång.'),
('The next step could be checking out the timetable and adjusting the appointments, by looking at the [Gantt chart]','Nästa steg kan vara att kontrollera tidsplanen och justera datumen i [Gantt chart]'),
('The next step could be to check out the timetable and adjusting the appointments, by looking at the [Gantt chart]','Nästa steg kan vara att kontrollera tidsplanen och justera datumen i [Gantt chart]')]
for sid in ['1585253','1585255','1585257','1585259','1585261','1585263','1585265']:
 t=src[sid]['text']
 for a,b in replacements:t=t.replace(a,b)
 for a,b in labels.items():t=t.replace('['+a+']','['+b+']')
 tr[sid]=t
assert len(tr)==18
(D/'translations.json').write_text(json.dumps(tr,ensure_ascii=False,indent=2)+'\n')
root={}
for s in src.values():
 parts=s['context'].split('\n')[0].replace('root -> ','').split(' -> ');node=root
 for k in parts[:-1]:node=node.setdefault(k,{})
 node[parts[-1]]=s['text']
(D/'source-dev.yml').write_text(yaml.safe_dump({'en':root},allow_unicode=True,sort_keys=False))
