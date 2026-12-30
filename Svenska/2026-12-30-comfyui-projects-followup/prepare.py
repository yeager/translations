import json
from pathlib import Path
p=Path(__file__).parent
base=p.parent/'comfyui-sv-completion-20261230'
en=json.loads((base/'source/en-main.json').read_text())
sv=json.loads((base/'sv-main.json').read_text())
texts={
'newTabStart':{
'addNodeHint':'Dubbelklicka var som helst för att lägga till en nod',
'askAgent':'Fråga agenten',
'askAgentHint':'Beskriv vad du vill skapa',
'askTheAgentAbout':'Fråga agenten ”{query}”',
'audioGeneration':'Ljudgenerering',
'clearSearch':'Rensa sökningen',
'downloadSize':'{size} att hämta',
'editedAgo':'Redigerad {time}',
'emptyWorkflow':'Tomt arbetsflöde',
'finding':'Söker …',
'imageGeneration':'Bildgenerering',
'justNow':'just nu',
'noMatchesAskAgent':'Inga träffar. Du kan fråga agenten i stället.',
'openFile':'Öppna en fil',
'openFileHint':'Läs in ett arbetsflöde från en .json-fil, bild eller video',
'popularTemplates':'Populära mallar',
'resultCount':'{count} träff | {count} träffar',
'resultCountOrAskAgent':'{count} träff, eller fråga agenten | {count} träffar, eller fråga agenten',
'results':'Arbetsflöden och mallar',
'screenLabel':'Startskärm',
'searchLabel':'Sök bland arbetsflöden och mallar',
'searchPlaceholder':'Sök bland arbetsflöden och mallar',
'seeAll':'Visa alla',
'sizeGigabytes':'{size} GB',
'sizeMegabytes':'{size} MB',
'startFromScratch':'Börja från början',
'templatesHint':'Bläddra bland färdiga arbetsflöden',
'threeDGeneration':'3D-generering',
'videoGeneration':'Videogenerering',
},
'projects':{
'assetOpenError':'Det gick inte att öppna objektet',
'assetsVisibilityNotice':'Alla med åtkomst till projektet kan se medier som laddas upp eller skapas här.',
'copy.copied':'Kopierad till {project}',
'copy.copiedDescription':'{name} finns nu i {project}. Originalet är oförändrat.',
'copy.copiedHeading':'Kopierat',
'copy.hint':'Endast projekt där du kan lägga till arbetsflöden visas.',
'copy.intro':'Kopiera ”{name}” till ett projekt. Originalet lämnas oförändrat.',
'copy.menuItem':'Kopiera till projekt …',
'copy.noProjects':'Inga projekt tillgängliga',
'copy.noProjectsMessage':'Du kan kopiera ett arbetsflöde till ett projekt där du är byggare eller projektadministratör. Du ingår inte i något projekt ännu.',
'copy.notCopiedHeading':'Inte kopierat',
'copy.notSynced':'Det här arbetsflödet har inte sparats på ditt konto ännu. Spara det och försök sedan igen.',
'copy.openCopy':'Öppna kopian',
'copy.outputs':'utdata',
'copy.project':'Projekt',
'copy.runs':'körningar',
'copy.search':'Sök projekt',
'copy.selectProject':'Välj projekt',
'copy.shareLinks':'delningslänkar',
'copy.theWorkflow':'arbetsflödet',
'copy.title':'Kopiera till projekt',
'create.buildNotAdded':'Projektet skapades, men det anpassade bygget kunde inte läggas till.',
'create.created':'Projektet har skapats',
'create.submit':'Skapa projekt',
'create.switchFailed':'Projektet är klart, men det gick inte att byta till det. Välj det i projektmenyn högst upp.',
'create.title':'Skapa projekt',
'deleteWorkflow.confirm':'Ta bort arbetsflöde',
'deleteWorkflow.restoreNotice':'Du kan kontakta supporten för att återställa det inom 30 dagar. Därefter raderas det permanent.',
'edit.saved':'Projektet har uppdaterats',
'edit.title':'Redigera projekt',
'errors.contentNotPublishable':'Innehåll i ett projekt kan inte publiceras. Byt till standardprojektet för att publicera.',
'errors.invalidRequest':'Kontrollera projektuppgifterna och försök igen.',
'errors.nameTaken':'Det finns redan ett projekt med det namnet. Välj ett annat namn.',
'errors.notFound':'Det här projektet hittades inte. Det kan ha tagits bort eller så har du inte längre åtkomst till det.',
'errors.notWorkspaceMember':'Dessa personer ingår inte längre i arbetsytan och har tagits bort från listan: {names}. Granska medlemmarna och försök igen.',
'errors.notWorkspaceMemberUnknown':'Några av de valda personerna ingår inte längre i arbetsytan. Granska medlemmarna och försök igen.',
'errors.permissionDenied':'Du saknar behörighet att göra detta i arbetsytan.',
'errors.plansUnavailable':'Det gick inte att öppna abonnemangen. Försök igen.',
'errors.unknown':'Något gick fel. Försök igen.',
'form.customBuild':'Anpassat bygge',
'form.customBuildAdd':'Lägg till ett anpassat bygge',
'form.customBuildCloudHint':'Valfritt. Körningar kan använda Comfy Cloud eller projektets bygge.',
'form.customBuildOwnHint':'Körningar i det här projektet använder endast dess egna byggen. Lägg till ett nu eller senare via Driftsätt.',
'form.customBuildPending':'Ett anpassat bygge läggs till när projektet har skapats.',
'form.customBuildRemoveLabel':'Ta bort anpassat bygge',
'form.descriptionPlaceholder':'Vad är syftet med projektet?',
'form.runOnOwn':'Endast byggen som lagts till i projektet',
'form.untitledDefault':'Namnlöst {number}',
'frozen.message':'Du kan visa ditt arbete, men redigering och körning är inte tillgängliga medan projektet är fryst.',
'frozen.title':'Projektet är skrivskyddat',
'frozen.workspaceMessage':'Ditt abonnemang omfattar inte längre projekt, så du kan inte skapa fler. Uppgradera för att skapa projekt igen.',
'frozen.workspaceTitle':'Projekten är skrivskyddade',
'limit.message':'Ditt abonnemang omfattar ett projekt. Uppgradera för att skapa fler. | Ditt abonnemang omfattar {count} projekt. Uppgradera för att skapa fler.',
'limit.messageNoCount':'Du har nått abonnemangets projektgräns. Uppgradera för att skapa fler.',
'limit.title':'Du har nått projektgränsen',
'members.clearSearch':'Rensa sökningen',
'members.noMatches':'Inga matchande medlemmar',
'members.ownersSeeOutputs':'Arbetsytans ägare kan se projektets resurser.',
'members.roleFor':'Roll för {name}',
'members.roles.admin':'Projektadministratör',
'members.roles.editor':'Redigerare',
'members.roles.viewer':'Läsare',
'members.searchLabel':'Sök medlemmar i arbetsytan',
'members.searchPlaceholder':'Bjud in via e-post',
'newProject':'Nytt projekt',
'notFound.itemMessage':'Det här objektet kan ha tagits bort eller vara otillgängligt för dig.',
'notFound.itemTitle':'Objektet hittades inte',
'switcher.defaultName':'Projekt',
'switcher.disabledReason':'Byter projekt …',
'switcher.escHint':'ESC',
'switcher.label':'Byt projekt, aktuellt projekt: {name}',
'switcher.manageProject':'Hantera projekt',
'switcher.noResults':'Inga projekt matchar ”{query}”.',
'switcher.searchPlaceholder':'Sök projekt',
'switcher.unsaved.message':'Dessa arbetsflöden har ändringar som inte har sparats ännu.',
'switcher.unsaved.tabsStayWithProject':'Öppna flikar stannar kvar i respektive projekt.',
}}
def flat(d,k=()):
 if isinstance(d,dict):
  for a,b in d.items():yield from flat(b,k+(a,))
 else:yield k,d
src=dict(flat(en));old=dict(flat(sv)); changes=[]
for group,entries in texts.items():
 for key,translation in entries.items():
  parts=(group,*key.split('.'))
  assert parts in src and parts not in old,parts
  d=sv
  for x in parts[:-1]:d=d.setdefault(x,{})
  d[parts[-1]]=translation
  changes.append({'key':'.'.join(parts),'en':src[parts],'sv':translation})
(p/'sv-main.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
