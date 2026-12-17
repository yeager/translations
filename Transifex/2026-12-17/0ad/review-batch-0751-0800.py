import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent; rows=json.loads((root/'current-rows.json').read_text());sel=rows[750:800]
fixes={
751:('”Brasidas tog ställning på landgången och höll därifrån tillbaka den stora mängd atenare som samlades mot honom. Först dödade han många av dem som gick till angrepp. Efter en stund träffades han av så många projektiler att han fick flera sår på framsidan av kroppen.” \\n— Diodorus Siculus om en tapper spartan i slaget vid Pylos (”Historiska biblioteket”, XXII, avsnitt 62)','Replaces the mistranslated “missiler” and awkward “kämpade bort”, and restores the attribution dash.'),
752:('”Platon definierade människan som ett tvåbent och fjäderlöst djur och fick applåder. Diogenes \\[från Sinope] plockade en fågel och tog med den in i föreläsningssalen och sade: Här är Platons människa. Därför lade man till följande i definitionen: med breda naglar.” \\n— Diogenes Laertios (”Om kända filosofers liv och tankar”, ”Diogenes”, avsnitt 40)','Corrects awkward syntax and uses NE’s Swedish name and title forms.'),
754:('”Det är inte så att jag är galen; mitt huvud är bara annorlunda än ditt.” \\n— Diogenes från Sinope (Stobaeus, ”Florilegium”, 51)','Corrects “mad” to “galen” and restores the missing Swedish form of the author’s name.'),
757:('”Främling, gå och säg spartanerna att vi ligger här och följer deras lagar.” \\n— Gravskriften vid Thermopyle över Leonidas och hans män (Herodotos, ”Historier”, VII. 228)','Uses the Swedish place and author names, and translates “lie here” accurately.'),
758:('”En fegis vänder sig bort, men den modige väljer faran.” \\n— Euripides (”Ifigenia i Tauris”)','Makes the comparison idiomatic and preserves the source meaning.'),
759:('”Prövningar gör modiga män modigare, men fega människor uträttar inget.” \\n— Euripides (”Ifigenia i Tauris”)','Uses a natural Swedish construction for gaining courage through hardship.'),
760:('”Fegisar är inte att räkna med i strid; de är där, men deltar inte.” \\n— Euripides (”Meleagros”)','Corrects the fable character’s misspelled name and clarifies the saying.'),
761:('”Ödet står alltid de försiktiga bi.” \\n— Euripides (”Pirithous”)','Uses an idiomatic Swedish rendering of “chance fights on the side of the prudent”.'),
762:('”Återvänd med din sköld eller på den.” \\n— Spartanska kvinnors avsked till sina krigare, en uppmaning som anspelar på att fegisar kastade bort skölden för att fly från striden (Plutarchos, ”Moralia”, ”Spartanska kvinnors tänkespråk”, 241f)','Corrects the awkward possessive construction and standardizes the author’s name.'),
763:('”Jag kom, jag såg, jag segrade.” \\n— Caesar, efter att ha besegrat Pharnakes II av Pontos i det första anfallet (Plutarchos, ”Parallella liv”, ”Caesar”, avsnitt 50)','Restores the punctuation and replaces the false friend “dirigerat” with “besegrat”.'),
766:('”Efter att striderna pågått från middagstid nästan till solnedgången och utgången fortfarande var oviss, gick tyskarna på ena sidan till samlad attack och drev fienden tillbaka. När fienden flydde omringades bågskyttarna och höggs ned.” \\n— Caesar om slaget vid Alesia (”Det galliska kriget”, VII. 80)','Replaces the literal “kompakt kropp” and “skars i bitar” with natural battle terminology.'),
767:('”Alla centurioner i den fjärde kohorten dödades och fanbäraren stupade; själva fälttecknet gick förlorat. Nästan alla centurioner i de övriga kohorterna sårades eller dödades, däribland legionens främste centurion, Publius Sextius Baculus, en mycket tapper man. Han var så utmattad av sina många svåra sår att han knappt kunde stå.” \\n— Caesar om slaget vid Sabis (”Det galliska kriget”, II. 25)','Corrects the repeated verb, “chefshövding” and the mistranslation of “support himself”.'),
768:('”Men fienden \\[…] visade ett sådant mod att männen i de bakre leden, när de främsta stupade, ställde sig ovanpå dem och fortsatte striden från likhögen. När även de dödades växte högen, och de överlevande använde den som höjd för att kasta projektiler mot våra män eller fånga upp våra spjut och kasta tillbaka dem.” \\n— Caesar om slaget vid Sabis (”Det galliska kriget”, II. 27)','Replaces “rangen”, “missiler” and “utsiktsplats” with accurate Swedish.'),
769:('”Tärningen är kastad.” \\n— Caesar, när han korsade Rubicon med sin legion på väg in i Italien – ett brott som kunde ge dödsstraff och ledde till inbördeskriget mot Pompejus (Suetonius, ”De tolv kejsarnas liv”, 32)','Corrects “dödligt brott” and clarifies the crime and route.'),
770:('”Jag skulle hellre vara den främste här än den näst främste i Rom.” \\n— Caesar, när han passerade genom en barbarby i Alperna (Plutarchos, ”Parallella liv”, ”Caesar”, avsnitt 11)','Renders “first man” and “second man” as relative standing.'),
772:('”Om en man slår ut en annan mans öga, ska hans eget öga slås ut.” \\n— Hammurabi (Hammurabis lag, avsnitt 196)','Corrects the false-friend verb “släcker” and the spelling of Hammurabi.'),
774:('”Låt oss göra slut på romarnas oro, eftersom de inte kan vänta på att en gammal man ska dö.” \\n— Hannibals sista ord före självmordet, i exil medan Flaminius pressade den lokale härskaren att utlämna honom (Livius, ”Roms historia”, XXXIX. 51)','Clarifies the meaning and improves the sentence structure.'),
775:('”De är den mest omänskliga och arroganta nationen. Romarna \\[romarna] anser att världen tillhör dem och ska lyda deras vilja. De anser sig ha rätt att bestämma vilka vi ska föra krig mot och med vilka vi ska sluta fred.” \\n— Hannibal till sina trupper (Livius, ”Roms historia”, XXI. 44)','Corrects the mistranslation of “subject to their pleasure” and fixes the attribution syntax.'),
776:('”Var modiga och ge upp allt hopp om något annat än seger eller död.” \\n— Hannibal till sina trupper (Livius, ”Roms historia”, XXI. 44)','Uses a natural Swedish formulation for the rallying cry.'),
777:('”Krig är alltings fader och härskare: vissa har det gjort till gudar, andra till människor, några till slavar och andra till fria.” \\n— Herakleitos (Hippolytos, ”Vederläggningen av alla heresier”, IX. 4)','Improves the parallel structure and uses the Swedish form of the author’s name.'),
778:('”Du kan inte stiga ner i samma flod två gånger.” \\n— Herakleitos (Platon, ”Kratylos”, 402a)','Uses the conventional present-tense form of the aphorism.'),
779:('”Det är bättre att väcka avund än medlidande.” \\n— Herodotos (”Historier”, III. 52)','Replaces the uncommon and awkward “ömkad” construction.'),
780:('”I milda trakter föds vekliga män.” \\n— Herodotos (”Historier”, IX. 122)','Uses idiomatic Swedish for the contrast in the saying.'),
783:('”Spartanerna utkämpade en minnesvärd strid och visade tydligt att de var experter som kämpade mot amatörer.” \\n— Herodotos (”Historier”, VII. 211)','Translates the source’s bracketed gloss without leaving an English ethnonym.'),
784:('”När Dienekes fick höra \\[…] att barbarernas pilar i så stort antal skymde solen, sade han \\[Dienekes] \\[…] att deras gäst \\[…] kom med mycket goda nyheter: om mederna skymde solen skulle striden mot dem utkämpas i skuggan, inte i solen.” \\n— Herodotos om Dienekes, som enligt traditionen var den modigaste spartanska soldaten vid Thermopyle (Polybios, ”Historier”, VII. 226)','Replaces the ungrammatical opening and uses established Swedish names.'),
785:('”De besked som vart och ett av oraklen i Delfi och Thebe gav Krösus var desamma: Om han förde en armé mot perserna skulle han förgöra ett mäktigt rike.” \\n— Herodotos, som senare berättade att riket Krösus förgjorde var hans eget (”Historier”, I. 53)','Corrects “judgment” to the oracles’ prediction and improves the syntax.'),
786:('”Han \\[kung Dareios] frågade vilka atenarna var. När han fick svar bad han att få sin båge, satte en pil på strängen och sköt den upp i himlen. När han släppte pilen sade han: Zeus, låt mig hämnas på atenarna!” \\n— Herodotos om hur atenarnas stöd till det joniska upproret väckte den persiske kungen Dareios I:s vrede (”Historier”, V. 105)','Corrects “ropade på sin båge”, the prayer’s grammar and “fångade ... vrede”.'),
787:('”Varje dag när middagen dukades fram bad han en av sina tjänare att tre gånger upprepa: Herre, kom ihåg atenarna!” \\n— Herodotos om hur atenarnas stöd till det joniska upproret ledde till perserkrigen (”Historier”, V. 105)','Makes the word order and direct speech idiomatic.'),
788:('”Det erövrade Grekland tog sin vildsinte erövrare till fånga och förde sin konst till det lantliga Latium.” \\n— Horatius (”Brev”, epistel I, 156–157)','Restores the missing opening quotation mark and attribution dash.'),
791:('”Det är ljuvt och hedervärt att dö för sitt land.” \\n— Horatius (”Sånger”, III, sång II, 13)','Corrects the literal “sött” and capitalized generic title.'),
796:('”Gift dig med en god man och föd goda barn.” \\n— Leonidas till sin hustru, som frågade vad hon skulle göra om han dog innan han gav sig av till Thermopyle (Plutarchos, ”Moralia”, ”Spartanska tänkespråk”, 225a)','Corrects the verb form and standardizes the author and place names.'),
798:('”En del låg kvar vid liv med uppskurna lår och senor. De blottade nacke och strupe och bad sina besegrare tömma de sista dropparna blod ur dem. Andra hittades med huvudet nedgrävt i gropar som de tydligen hade grävt åt sig själva.” \\n— Livius om följderna av slaget vid Cannae, där Hannibal tillfogade romarna det största nederlaget i deras historia (”Roms historia”, XXII. 51)','Repairs agreement and syntax in the description of the wounded survivors.'),
800:('”En stad är väl befäst om den har en mur av människor i stället för tegel.” \\n— Lykurgos av Sparta (Plutarchos, ”Parallella liv”, ”Lykurgos”, avsnitt 19)','Uses the established Swedish name and natural conditional phrasing.'),
}
review=[];changes=[]
for i,r in enumerate(sel,751):
 src=r['source'].get('other','');before=r['target'].get('other','')
 if i in fixes:after,reason=fixes[i]
 else:after=before;reason='Radgranskad rad för rad mot källtexten: betydelse, svenska, namn, skiljetecken och formatering är godtagbara.'
 # normalize historical references throughout all current strings, using NE spellings.
 after=after.replace('Plutarchus','Plutarchos').replace('Diogenes Laertius','Diogenes Laertios').replace('”De berömda filosofernas liv och åsikter”','”Om kända filosofers liv och tankar”').replace('”Parallela liv”','”Parallella liv”').replace('Thermopylae','Thermopyle').replace('Herodotus','Herodotos').replace('Polybius','Polybios').replace('Meleaager','Meleagros').replace('Lycurgus','Lykurgos')
 if '\\n— ' in src and '\\n— ' not in after:
  import re
  after=re.sub(r'\\\\n(?=[^\\\\])',r'\\\\n— ',after,count=1)
  if after!=before:reason += ' Restores the em dash in the source attribution and standardizes Swedish historical names.'
 dec='change' if after!=before else 'keep'
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':dec,'rationale':reason};review.append(x)
 if dec=='change':changes.append(x.copy())
(root/'line-review-0751-0800.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[751,800],'rows_reviewed':50,'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after']);
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0751-0800.sv.po'))
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
rb=[];patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id'];g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];live=(a.get('strings') or {}).get('other','')
 if live==x['after']:
  if a.get('reviewed') is not True:p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 elif live==x['before']:
  p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':x['after']},'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 else:raise RuntimeError('Conflict at row '+str(x['row']))
 g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=(a.get('strings') or {}).get('other','')
 if got!=x['after'] or a.get('reviewed') is not True:raise RuntimeError('Readback mismatch at row '+str(x['row']))
 rows[x['row']-1]['target']={'other':got};rows[x['row']-1]['reviewed_flag']=True
 rb.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'patch_sent_this_script':got!=x['before'],'reviewed_flag':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-0751-0800-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(rb),'patches_sent':patches,'verified':len(rb),'reviewed_status_verified':len(rb),'changes':rb},ensure_ascii=False,indent=2)+'\n')
(root/'batch-0751-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'patches_sent':patches,'live_readbacks':len(rb),'reviewed_status_verified':len(rb)}))
