import json
from pathlib import Path
out=Path(__file__).parent
src=out/'source'
settings={
'Comfy_Canvas_SmartGuides_Enabled.name':'Fäst vid närliggande noder, grupper och ledningar när du drar och ändrar storlek',
'Comfy_Canvas_SmartGuides_Enabled.tooltip':'Visar hjälplinjer och fäster vid linjerade kanter, jämna avstånd och raka ledningar. Håll ned Skift för att i stället fästa vid rutnätet.',
'Comfy_Canvas_SmartGuides_Gap.name':'Avstånd vid fästning intill en annan nod',
'Comfy_Canvas_SmartGuides_SnapDistance.name':'Fästavstånd (bildpunkter på skärmen)',
'Comfy_Canvas_SmartGuides_SnapToEdges.name':'Fäst vid kanterna på andra noder och grupper',
'Comfy_Canvas_SmartGuides_SnapToSpacing.name':'Fäst så att avstånden mellan noderna blir jämna',
'Comfy_Canvas_SmartGuides_SnapToWires.name':'Fäst så att ledningarna blir raka',
'Comfy_Cloud_AskBeforeCompatibilityCheck.name':'Fråga innan nod- och modellnamn skickas för kontroll av kompatibilitet med Comfy Cloud',
'Comfy_ErrorSystem_AutoReplaceMissingModels.name':'Ersätt saknade modeller automatiskt',
'Comfy_ErrorSystem_AutoReplaceMissingModels.options.Alternative quantization':'Alternativ kvantisering',
'Comfy_ErrorSystem_AutoReplaceMissingModels.options.Exact name':'Exakt namn',
'Comfy_ErrorSystem_AutoReplaceMissingModels.options.Never':'Aldrig',
'Comfy_ErrorSystem_AutoReplaceMissingModels.tooltip':'Om ett arbetsflöde hänvisar till en modell som saknas och exakt en tillgänglig modell matchar, används den och ändringen visas i en avisering. ”Exakt namn” matchar samma filnamn som har flyttats till eller från en undermapp. ”Alternativ kvantisering” matchar även samma modell med en annan kvantisering.',
'Comfy_ErrorSystem_ShowMissingNodes.name':'Visa saknade noder på fliken Problem',
'Comfy_ErrorSystem_ShowMissingNodes.tooltip':'När detta är avstängt visas saknade nodpaket inte på fliken Problem och deras noder markeras inte. Arbetsflödet kan fortfarande inte köras förrän de har installerats.',
'Comfy_Node_DownscaleImagePreviews.name':'Skala ned stora bildförhandsvisningar',
'Comfy_Node_DownscaleImagePreviews.tooltip':'I noder 2.0 visas stora bilder på noderna som kopior med högst 1 024 bildpunkter på längsta sidan, så att många stora förhandsvisningar inte gör gränssnittet långsamt. Stäng av för att alltid visa originalet.',
'Comfy_TrimFloatTrailingZeros.name':'Dölj avslutande nollor i flyttalsfält',
'Comfy_TrimFloatTrailingZeros.tooltip':'Visar 1,50 som 1,5 och 2,00 som 2.',
'Comfy_VueNodes_CaseInsensitiveModelSort.name':'Sortera utan hänsyn till skiftläge',
'Comfy_VueNodes_CaseInsensitiveModelSort.tooltip':'Endast i noder 2.0. Sortera fillistor, till exempel modellistor, alfabetiskt utan hänsyn till stora och små bokstäver, även för kontrollen efter generering. Listor som servern skickar i en avsiktlig ordning behåller den.',
'Comfy_VueNodes_HideSafeModelExtensions.name':'Dölj filändelserna .safetensors och .sft',
'Comfy_VueNodes_HideSafeModelExtensions.tooltip':'Endast i noder 2.0. Dölj dessa filändelser i stängda modellfält. Andra filändelser visas fortfarande. Alternativen i rullgardinslistan och sparade värden behåller fullständiga filnamn.',
'Comfy_VueNodes_ShowNestedValuePath.name':'Visa sökvägen för värden i undermappar',
'Comfy_VueNodes_ShowNestedValuePath.options.Always':'Alltid',
'Comfy_VueNodes_ShowNestedValuePath.options.Never':'Aldrig',
'Comfy_VueNodes_ShowNestedValuePath.options.When Locked':'När fältet är låst',
'Comfy_VueNodes_ShowNestedValuePath.tooltip':'Endast i noder 2.0. Visa mappsökvägen före filnamnet i stängda modellfält. ”När fältet är låst” visar sökvägen bara när fältet är låst till en mapp. Då visas sökvägen relativt den låsta mappen för värden i den, medan övriga värden visar hela sökvägen.',
'Comfy_Workflow_DefaultGraph.name':'Noddiagram som läses in när inget arbetsflöde är öppet',
'Comfy_Workflow_DefaultGraph.options.Default':'Standard',
'Comfy_Workflow_DefaultGraph.options.Empty':'Tomt',
'Comfy_Workflow_DefaultGraph.options.Stable Diffusion 1_5':'Stable Diffusion 1.5',
'Comfy_Workflow_DefaultGraph.options.Z-Image Turbo':'Z-Image Turbo',
'LiteGraph_Reroute_PreferLinkReroutes.name':'Använd ledningsomdirigeringar i stället för omdirigeringsnoder',
'LiteGraph_Reroute_PreferLinkReroutes.tooltip':'Omvandlar omdirigeringsnoder som stöds till ledningsomdirigeringar när ett arbetsflöde läses in, döljer omdirigeringsnoden i nodsökningen och låter kortkommandon skapa ledningsomdirigeringar.',
}
commands={
'Comfy_Canvas_ConvertSetGetNodesToNamedLinks.label':'Omvandla Set/Get-noder till namngivna länkar',
'Comfy_Canvas_CycleLinkVisibility.label':'Växla länkvisning på arbetsytan',
'Comfy_Canvas_SelectedNodes_ConvertOutputsToNamedLinks.label':'Omvandla utdata från markerade noder till namngivna länkar',
'Comfy_Canvas_ToggleSelectedNodes_Links.label':'Visa eller dölj länkar på markerade noder',
'Comfy_ExportWorkflowImage.label':'Exportera bild av arbetsflödet',
'Comfy_NewTabStart_FocusSearch.label':'Flytta fokus till startsidans sökfält',
}
def flat(d,k=()):
 if isinstance(d,dict):
  for a,b in d.items():yield from flat(b,k+(a,))
 else:yield k,d
def write(name, additions):
 en=json.loads((src/f'en-{name}.json').read_text()); sv=json.loads((src/f'sv-{name}.json').read_text())
 source=dict(flat(en)); target=dict(flat(sv))
 missing=source.keys()-target.keys()
 mapped={tuple(k.split('.')):v for k,v in additions.items()}
 assert set(mapped)==missing,(set(mapped)-missing,missing-set(mapped))
 for key,value in mapped.items():
  d=sv
  for k in key[:-1]:d=d.setdefault(k,{})
  d[key[-1]]=value
 assert not (source.keys()-dict(flat(sv)).keys())
 (out/f'sv-{name}.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
 return len(mapped)
print('settings',write('settings',settings),'commands',write('commands',commands))
a=json.loads((src/'sv-main.json').read_text())
a['workspacePanel']['billingStatus']['lowCredits']['localBody']='Du har {credits} kredit kvar. Lägg till krediter för att fortsätta köra partnernoder. | Du har {credits} krediter kvar. Lägg till krediter för att fortsätta köra partnernoder.'
(out/'sv-main.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
from collections import defaultdict,Counter
import re
en=json.loads((src/'en-main.json').read_text())
source=dict(flat(en)); target=dict(flat(a)); variants=defaultdict(set)
for k,v in source.items():
 if k in target and isinstance(v,str) and isinstance(target[k],str):variants[v].add(target[k])
pattern=r'\{[\w.]+\}|@:[\w.]+|\|'
records=[]
for k in sorted(source.keys()-target.keys()):
 v=source[k]
 if not isinstance(v,str) or len(v)>50 or len(variants[v])!=1:continue
 if k[:3]==('credits','topUp','planCallout'):continue
 w=next(iter(variants[v]))
 if v=='Insufficient credits':w='För få krediter'
 w={'Message support':'Skicka meddelande till supporten','Queued':'I kö','On hold':'På vänt','Payment received':'Betalningen har tagits emot'}.get(v,w)
 if Counter(re.findall(pattern,v))!=Counter(re.findall(pattern,w)):continue
 # Preserve contextual plural forms and avoid reusing code or URLs.
 if 'http' in v or v.startswith('@:') or not w:continue
 d=a
 for part in k[:-1]:d=d.setdefault(part,{})
 d[k[-1]]=w
 records.append({'key':'.'.join(k),'en':v,'sv':w})
(out/'reused.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
(out/'sv-main.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
print('main exact matches',len(records))
