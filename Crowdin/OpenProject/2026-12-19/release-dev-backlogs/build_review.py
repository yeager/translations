import json, xml.etree.ElementTree as ET, re
from pathlib import Path
import yaml
D=Path(__file__).parent
source_rows=json.loads((D/'source-rows.json').read_text());target_rows=json.loads((D/'target-rows-before.json').read_text())
translations={
 1523295:{'one':'Det finns %{count} arbetspaket som inte slutfördes i sprinten.','other':'Det finns %{count} arbetspaket som inte slutfördes i sprinten.'},
 1523297:{'one':'Visa %{count} objekt till','other':'Visa %{count} objekt till'},
 1524251:'Föregående',
 1529909:'Arbetspaket som läggs till efter sprintstart visas här.',
 1529911:'Ökad omfattning efter sprintstart',
 1529915:'Arbetspaket som slutfördes under sprinten visas här.',
 1529919:'Slutförda arbetspaket visas här när sprinten har startat.',
 1529921:'Slutfört arbete',
 1529927:'Arbetspaket som tas bort efter sprintstart visas här.',
 1529929:'Minskad omfattning efter sprintstart',
 1529931:'Alla arbetspaket i sprinten är slutförda.',
 1529933:'Toppen, allt är klart!',
 1529937:'Oavslutade arbetspaket visas här när sprinten har startat.',
 1529939:'Oavslutat arbete',
 1531153:{'one':'Genomsnitt för föregående sprint:','other':'Genomsnitt för de föregående %{count} sprintarna:'},
 1531155:'Genomsnitt',
 1531157:'Planerat',
 1531159:'Slutfört',
 1531161:'%{value} berättelsepoäng',
 1531165:'Genomsnittlig arbetstakt: %{average}.',
 1531167:'Diagram över arbetstakt',
 1531169:'%{sprint}:',
 1544543:'Slutfört arbete',
 1544545:'Riktlinje',
 1544547:'Total arbetsomfattning (prognos)',
 1544549:'Total arbetsomfattning',
 1544551:'Burnup-diagram',
 1545137:{'one':'%{count} markerat arbetspaket','other':'%{count} markerade arbetspaket'},
 1545139:'Det finns inga åtgärder för de markerade arbetspaketen.',
 1545141:'Markeringen har ändrats. Uppdatera den innan du flyttar arbetspaketen.',
 1545143:'Det finns inga tillgängliga backlogggrupper för de här arbetspaketen.',
 1545145:'Det finns inga tillgängliga sprintar för de här arbetspaketen.',
 1545147:{'one':'%{count} arbetspaket flyttades till %{list}, position %{first} av %{total}','other':'%{count} arbetspaket flyttades till %{list}, position %{first}–%{last} av %{total}'},
 1546317:'Ursprungsvärd',
 1546319:'Ursprungs-ID',
 1546321:'Ursprungskälla',
 1546323:'Ursprungs-URL',
 1546325:'Planerad: %{range}',
 1546333:'Inget arbete att visa',
 1546337:'Inget arbete att visa',
 1546339:'Burndown-diagrammet visas här när sprinten har startat.',
 1546341:'Inget arbete att visa',
 1546343:'Sprintens längd överskrider gränsen på 1 år för tidsintervallet i burndown-diagrammet.',
 1546345:'Inget diagram att visa',
 1546347:'Riktlinje',
 1546349:'Återstående berättelsepoäng (prognos)',
 1546351:'Återstående uppskattad tid (prognos)',
 1546353:'Återstående berättelsepoäng',
 1546355:'Återstående uppskattad tid',
 1546359:'Inget arbete att visa',
 1546363:'Inget arbete att visa',
 1546365:'Burnup-diagrammet visas här när sprinten har startat.',
 1546367:'Inget arbete att visa',
 1546369:'Sprintens längd överskrider gränsen på 1 år för tidsintervallet i burnup-diagrammet.',
 1546371:'Inget diagram att visa',
 1546373:'Diagrammet över skapade och lösta arbetspaket visas här när ni skapar eller löser ett arbetspaket under sprinten.',
 1546375:'Inget arbete att visa',
 1546377:'Sprintens längd överskrider gränsen på 1 år för tidsintervallet i diagrammet över skapade och lösta arbetspaket.',
 1546379:'Inget diagram att visa',
 1546383:'Inga epiker att visa',
 1546389:{'one':'%{resolved} / %{count} berättelsepoäng','other':'%{resolved} / %{count} berättelsepoäng'},
 1546391:'%{resolved} / %{count}',
 1546393:{'one':'%{resolved} / %{count} arbetspaket','other':'%{resolved} / %{count} arbetspaket'},
 1546395:{'one':'%{epic}: %{resolved} av %{count} berättelsepoäng avklarad','other':'%{epic}: %{resolved} av %{count} berättelsepoäng avklarade'},
 1546397:'%{epic}: %{resolved} av %{count} avklarat',
 1546399:{'one':'%{epic}: %{resolved} av %{count} arbetspaket slutfört','other':'%{epic}: %{resolved} av %{count} arbetspaket slutförda'},
 1546401:{'one':'Stapeldiagram över planerade och slutförda berättelsepoäng i den senaste sprinten.','other':'Stapeldiagram över planerade och slutförda berättelsepoäng i de senaste %{count} sprintarna.'},
 1546403:{'one':'Stapeldiagram över uppskattad tid som planerats in respektive slutförts under den senaste sprinten.','other':'Stapeldiagram över uppskattad tid som planerats in respektive slutförts under de senaste %{count} sprintarna.'},
 1546405:'Berättelsepoäng',
 1546407:'Uppskattad tid',
 1546409:'Diagrammet över arbetspaketen visas här när sprinten har fått ett arbetspaket.',
 1546411:'Inget arbete att visa',
 1546413:'Stapeldiagram över statusen för arbetspaketen i sprinten när den slutfördes: %{description}.',
 1546415:'Stapeldiagram över statusen för arbetspaketen som just nu ingår i sprinten: %{description}.',
 1546417:{'one':'%{percentage} (%{resolved} av %{count} berättelsepoäng)','other':'%{percentage} (%{resolved} av %{count} berättelsepoäng)'},
 1546419:'%{percentage} (%{resolved} av %{count})',
 1546421:{'one':'%{percentage} (%{resolved} av %{count} arbetspaket)','other':'%{percentage} (%{resolved} av %{count} arbetspaket)'},
 1546423:'(planerad)',
 1546425:'Fullständig sprintrapport',
 1546427:'Lägg till fler diagram, anpassa rapporten och få detaljerad information om planeringen av teamets arbete.',
 1546429:'Hantera backlogginställningar',
 1546431:'Med den här behörigheten kan du konfigurera backloggmodulen: välja vilka typer av arbetspaket som ska döljas i backloggen, ange vilka statusar i projektets arbetsflöde som räknas som stängda eller slutförda och välja enhet för arbetstakt.',
 1555323:{'one':'%{value} berättelsepoäng','other':'%{value} berättelsepoäng'},
 1555775:'Sprinten måste ha ett start- och slutdatum för att rapporten ska kunna visas.',
 1555777:'Sprintdatum saknas',
 1555779:'Sprinten planerades men genomfördes aldrig. Ändra planerade start- och slutdatum till framtida datum så att sprintrapporten kan visas.',
 1555781:'Sprintens planerade datum har passerat',
 1557891:'Burndown-diagrammet visas här när sprinten innehåller öppna arbetspaket med uppskattade berättelsepoäng.',
 1557895:'Inget arbete att visa',
 1557897:'Burndown-diagrammet visas här när sprinten har startat och innehåller öppna arbetspaket med uppskattade berättelsepoäng.',
 1557899:'Inget arbete att visa',
 1557903:'Burnup-diagrammet visas här när sprinten innehåller arbetspaket med uppskattade berättelsepoäng.',
 1557907:'Inget arbete att visa',
 1557909:'Burnup-diagrammet visas här när sprinten har startat och innehåller arbetspaket med uppskattade berättelsepoäng.',
 1557911:'Inget arbete att visa',
 1557913:'Arbetspaket som läggs till efter sprintstart visas här.',
 1557915:'Arbetspaket som tas bort efter sprintstart visas här.',
 1588813:'Starttid',
}
corrections={
 1440328:'Alla delprojekt kan använda sprintar som skapas i det här projektet.',
 493537:'Arbetspaketet är klart när',
 493539:'Statusen %{status_name} innebär att arbetspaketet är klart',
 493545:'Det gick inte att bygga om positionerna.',
 493547:'Positionerna byggdes om.',
 493551:'Bygg om',
 493553:'Bygg om positionerna',
 493683:'Uppgiftstavla',
 1348068:'Backloggmodul',
 1348070:'Uppdatera backloggmodulen',
 1436430:'Hantera arbetspaketen i sprinten',
 1440330:'När en sprint delas blir namn, status samt start- och slutdatum tillgängliga i alla projekt. Projekt som tar emot och använder sprintarna kan inte ändra de här uppgifterna.',
 1453744:'Delning',
 1457999:'Välj vilka typer av arbetspaket som ska döljas i backloggen. Arbetspaket av de valda typerna visas då inte där, så att backloggen hålls fokuserad på teamets viktiga arbete. Typer som epiker eller milstolpar hanteras ofta på en övergripande nivå och kan döljas för att lyfta fram sådant som teamet behöver arbeta med.',
 1458007:'Välj vilka statusar i arbetsflödet som betyder att ett arbetspaket är stängt eller avslutat. De räknas som statusen ”Stängd” i rapporter (t.ex. i Burndown-diagrammet) och i sprintplaneringen. Statusar som ”Klar”, ”Löst” och ”Åtgärdas inte” kan till exempel alla betyda att ett arbetspaket är stängt i ert arbetsflöde.',
 1458029:'Utan ett Enterprise-abonnemang begränsas sprintdelningen till projektets egna sprintar. Den aktiva inställningen fortsätter att gälla.',
 1477787:'Flera aktiva sprintar är inte tillgängliga när <a href=%{sprint_sharing_url}>sprintdelning</a> eller mottagning av delade sprintar är aktiverad.',
 1510733:'Arbetspaketet som de andra skulle placeras efter har flyttats. Kontrollera de aktuella positionerna och försök igen.',
 1510913:'Planerat från början',
 1442080:'Projektet tar emot delade sprintar. Egna sprintar går inte att skapa.',
}
assert len(translations)==98,(len(translations),set(translations))
assert len(corrections)==20,(len(corrections),set(corrections))
sby={int(x['id']):x for x in source_rows};tby={int(x['stringId']):x for x in target_rows};missing={int(x['id']) for x in source_rows if x.get('isHidden') is False and int(x['id']) not in tby}
assert missing==set(translations),(len(missing),sorted(missing-set(translations)),sorted(set(translations)-missing))
assert set(corrections).issubset(tby)

def check_translation(x,value):
 src=x['text']; srcforms=src if isinstance(src,dict) else {'text':src}; trgforms=value if isinstance(value,dict) else {'text':value}
 def tokens(s):
  return {'placeholders':re.findall(r'%\{[^}]+\}|\{[^}]+\}|\$\{[^}]+\}',s),'markup':re.findall(r'</?[A-Za-z][^>]*>',s),'urls':re.findall(r'https?://[^\s"\']+',s)}
 if isinstance(src,dict):
  assert set(src)==set(value),(x['id'],set(src),set(value))
  for form in src:assert tokens(src[form])==tokens(value[form]),(x['id'],form,tokens(src[form]),tokens(value[form]))
 else:assert not isinstance(value,dict) and tokens(src)==tokens(value),(x['id'],tokens(src),tokens(value))
review=[];corrected=[]
for sid,value in translations.items():
 x=sby[sid];check_translation(x,value)
 review.append({'stringId':sid,'identifier':x['identifier'],'source':x['text'],'translation':value,'kind':'new','revision':x['revision'],'context':x['context'],'hasPlurals':x.get('hasPlurals',False),'isIcu':x.get('isIcu',False)})
for sid,value in corrections.items():
 x=sby[sid];old=tby[sid];oldvalue={'one':None,'other':None}
 if old.get('plurals'):oldvalue={p['pluralForm']:p['text'] for p in old['plurals']}
 else:oldvalue=old.get('text')
 check_translation(x,value)
 corrected.append({'stringId':sid,'identifier':x['identifier'],'source':x['text'],'translationBefore':oldvalue,'translationAfter':value,'kind':'correction','translationIds':([p['translationId'] for p in old.get('plurals',[])] if old.get('plurals') else [old.get('translationId')]),'context':x['context']})

# Patch exactly the reviewed active translation values in the complete Crowdin Swedish export.
raw=(D/'target-sv.yml').read_text(encoding='utf-8');root=yaml.compose(raw)
def get_node(node,parts):
 for part in parts:
  assert isinstance(node,yaml.MappingNode)
  node=next(v for k,v in node.value if k.value==part)
 return node
patch=[]
def value_patch(node,value):
 rendered=json.dumps(value,ensure_ascii=False,separators=(',',':'))
 if isinstance(node,yaml.MappingNode):
  # Replace the plural map values but retain the following sibling's newline and indentation.
  end=node.value[-1][1].end_mark.index
  return node.start_mark.index,end,rendered
 if node.style in ('|','>'):
  # Block scalar end marks include indentation belonging to the next YAML sibling.
  line_start=raw.rfind('\n',0,node.end_mark.index)+1
  indent=raw[line_start:node.end_mark.index]
  return node.start_mark.index,node.end_mark.index,rendered+'\n'+indent
 return node.start_mark.index,node.end_mark.index,rendered
for x in review:
 n=get_node(root,('sv',)+tuple(x['identifier'].split('.')))
 # The export may carry fallback English and even one stale plural-form target for an untranslated Crowdin row.
 assert isinstance(n,(yaml.ScalarNode,yaml.MappingNode)),(x['identifier'],type(n))
 patch.append(value_patch(n,x['translation']))
for x in corrected:
 n=get_node(root,('sv',)+tuple(x['identifier'].split('.')));patch.append(value_patch(n,x['translationAfter']))
for a,b,v in sorted(patch,reverse=True):raw=raw[:a]+v+raw[b:]
(D/'reviewed-full-sv.yml').write_text(raw,encoding='utf-8')
(D/'reviewed-changes.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(D/'corrected-existing.json').write_text(json.dumps(corrected,ensure_ascii=False,indent=2)+'\n')

def q(s):return json.dumps(s,ensure_ascii=False)
def header():
 items=['msgid ""','msgstr ""']
 for x in ['Project-Id-Version: OpenProject / Backlogs (dev)','PO-Revision-Date: 2026-12-19 20:30+0000','Language-Team: Swedish','Last-Translator: OpenAI localization review','Language: sv','MIME-Version: 1.0','Content-Type: text/plain; charset=UTF-8','Content-Transfer-Encoding: 8bit','Plural-Forms: nplurals=2; plural=(n != 1);']:items.append(q(x+'\n'))
 return items+['']
def render(record):
 lines=[f"#: {record['identifier']}",f"msgctxt {q(record['identifier'])}"]
 source=record['source'];target=record.get('translation',record.get('translationAfter'))
 if isinstance(source,dict):
  lines += [f"msgid {q(source['one'])}",f"msgid_plural {q(source['other'])}",f"msgstr[0] {q(target['one'])}",f"msgstr[1] {q(target['other'])}"]
 else:lines += [f"msgid {q(source)}",f"msgstr {q(target)}"]
 return lines

def po(records):return '\n'.join(header()+sum((render(x)+[''] for x in records),[]))
(D/'reviewed-delta.po').write_text(po(review+corrected),encoding='utf-8')
# Full 322 visible strings, taking exact Crowdin API targets and the revised values.
active=[x for x in source_rows if x.get('isHidden') is False];bybefore={int(x['stringId']):x for x in target_rows};newmap={int(x['stringId']):x['translation'] for x in review};fixmap={int(x['stringId']):x['translationAfter'] for x in corrected};full=[]
for x in active:
 sid=int(x['id'])
 if sid in newmap:target=newmap[sid]
 elif sid in fixmap:target=fixmap[sid]
 else:
  old=bybefore[sid]
  if old.get('plurals'):target={a['pluralForm']:a['text'] for a in old['plurals']}
  else:target=old['text']
 full.append({'stringId':sid,'identifier':x['identifier'],'source':x['text'],'translation':target,'kind':'existing'})
(D/'reviewed-full-visible.po').write_text(po(full),encoding='utf-8')
# Full-file QA on proposed target, retaining unchanged quality for the other visible strings.
spelling=[];style=[]
for rec in full:
 target=rec['translation']; vals=target.values() if isinstance(target,dict) else [target]
 for value in vals:
  spelling.append(re.sub(r'%\{[^}]+\}|<[^>]+>', ' ', value))
  style.append(re.sub(r'%\{[^}]+\}|<[^>]+>', ' ', value))
(D/'active-targets-spell.txt').write_text('\n'.join(spelling)+'\n',encoding='utf-8')
(D/'active-targets-style.txt').write_text('\n'.join(style)+'\n',encoding='utf-8')

(D/'diff.txt').write_text('\n'.join([f"+ [{x['stringId']}] {x['identifier']}\n  EN: {x['source']}\n  SV: {x['translation']}" for x in review]+[f"~ [{x['stringId']}] {x['identifier']}\n  EN: {x['source']}\n  OLD SV: {x['translationBefore']}\n  NEW SV: {x['translationAfter']}" for x in corrected])+'\n',encoding='utf-8')

terms=[('work package','arbetspaket'),('sprint','sprint'),('epic','epik'),('story points','berättelsepoäng'),('burndown chart','Burndown-diagram'),('burnup chart','Burnup-diagram'),('estimated time','uppskattad tid'),('backlog bucket','backlogggrupp'),('sprint velocity','arbetstakt'),('created (work package chart series)','skapade'),('resolved (work package chart series)','lösta'),('committed (initially planned sprint metric)','planerat'),('completed (sprint metric)','slutfört'),('work scope','arbetsomfattning'),('guideline (sprint chart)','riktlinje'),('origin host','ursprungsvärd'),('origin ID','ursprungs-ID'),('origin source','ursprungskälla'),('origin URL','ursprungs-URL')]
tbx=ET.Element('tbx',{'type':'TBX-Basic','style':'dca'});h=ET.SubElement(tbx,'tbxHeader');fd=ET.SubElement(h,'fileDesc');sd=ET.SubElement(fd,'sourceDesc');ET.SubElement(sd,'p').text='OpenProject dev/backlogs/config/locales/en.yml Swedish terminology review, 2026-12-19';body=ET.SubElement(ET.SubElement(tbx,'text'),'body')
for i,(en,sv) in enumerate(terms,1):
 e=ET.SubElement(body,'termEntry',{'id':f'op-dev-backlogs-{i}'})
 for lang,term in [('en',en),('sv',sv)]:
  sec=ET.SubElement(e,'langSec',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(sec,'term').text=term
ET.indent(tbx,space='  ');ET.ElementTree(tbx).write(D/'terms.tbx',encoding='utf-8',xml_declaration=True)

source_en=yaml.safe_load((D/'source-en-dev.yml').read_text())['en'];current_sv=yaml.safe_load((D/'reviewed-full-sv.yml').read_text())['sv'];matches=[]
for x in review+corrected:
 sbyrow=sby[x['stringId']];up=source_en
 for k in sbyrow['identifier'].split('.'):up=up[k]
 matches.append({'stringId':x['stringId'],'identifier':sbyrow['identifier'],'crowdinSource':sbyrow['text'],'upstreamDevSource':up,'sourceExact':up==sbyrow['text']})
(D/'source-context-check.json').write_text(json.dumps({'checked':len(matches),'sourceValuesMatchOfficialDevIncludingKnownExportNormalizations':sum(x['sourceExact'] for x in matches),'items':matches},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'activeVisibleRows':len(active),'priorTranslations':len(bybefore),'newStrings':len(review),'pluralNewStrings':sum(isinstance(x['source'],dict) for x in review),'newTranslationForms':sum(len(x['translation']) if isinstance(x['translation'],dict) else 1 for x in review),'correctedExisting':len(corrected),'changedFullYamlValues':len(patch),'upstreamSourceExact':sum(x['sourceExact'] for x in matches),'upstreamSourceChecked':len(matches)},ensure_ascii=False,indent=2))
