import json
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text())
translations={
700:'Alternativa sandiga klippor',701:'Snöiga klippor',702:'Tropiska klippor',703:'Bergiga klippor',
704:'Syntdräkt',705:'SYNTDRÄKT',706:'Rustningen ökar bärarens muskelstyrka och skyddar samtidigt mot de flesta faror i strid.',
707:'RÄLSKANON',708:'Rälskanon',709:'Stridsvagn/rälskanon',
710:'Det här tunga vapenfordonet är utrustat med en rälskanon som är vida överlägsen alla andra kinetiska vapen.',
711:'Svävartank/rälskanon',
712:'Det här automatiserade svävande fordonet är beväpnat med en kraftfull rälskanon som är vida överlägsen alla andra kinetiska vapen.',
713:'Tillverka rälskanonammunition (×60)',
714:'Rälskanonen är höjdpunkten inom kinetisk vapenteknik; dess projektiler far genom luften i hypersonisk hastighet.',
715:'Ammunition till rälskanon för tungt vapenfordon',716:'Elektromagnetiska vapen',717:'Elektromagnetisk pistol',
718:'Den här elektromagnetiska pistolen kan tränga igenom nästan alla typer av rustning som jordens forskare känner till, även fordonsrustning.',
719:'Magasin till elektromagnetisk pistol',720:'Elektromagnetiskt gevär',
721:'Det här automatgeväret bygger på teknik för elektromagnetisk acceleration och är avsett att oskadliggöra tungt bepansrade soldater och lätta stridsfordon.',
722:'Magasin till elektromagnetiskt gevär',723:'Elektromagnetiskt prickskyttegevär',
724:'Det här prickskyttegeväret bygger på teknik för elektromagnetisk acceleration och kan tränga igenom alla kroppsskydd som människan känner till samt de flesta fordonsrustningar.',
725:'Magasin till elektromagnetiskt prickskyttegevär',726:'Tungt elektromagnetiskt gevär',
727:'Den tyngsta modellen av elektromagnetiskt gevär kan tränga igenom all slags rustning och passar utmärkt mot tungt bepansrade fordon.',
728:'Magasin till tungt elektromagnetiskt gevär',
729:'Demontering: Magasin till utomjordiskt lasergevär',730:'Demontering: Magasin till plasmakarbin',
731:'Demontering: Magasin till plasmaprickskyttegevär',732:'Demontering: Magasin till plasmapistol',
733:'Demontering: Magasin till plasmagevär',734:'Demontering: Magasin till plasmakanon',
735:'Demontering: Magasin till tung plasmakanon',736:'Demontering: Magasin till plasmaförstörare',
737:'Demontering: Utomjordisk handgranat',738:'Demontering: Blasterbomb',739:'Demontering: Bedövningsbomb',740:'Demontering: Eleriumbomb',
741:'MiB: anpassning av personlig rustning',742:'MiB: anpassning av kraftdräkt',
743:'MiB: anpassning av stormtruppsrustning',744:'MiB: demontering av stormtruppsrustning',
745:'Män i svart (avancerade)',746:'MiB-sectopod',747:'MiB-sectopod-terrorist',
748:'MiB-stormtrupp',749:'Tung MiB-stormtrupp',750:'Automatkarbin',
751:'Automatkarbinen är främst ett medeldistansvapen, men är mångsidig och fungerar i de flesta roller på slagfältet.{NEWLINE}>Automatsalva: 4 skott',
752:'Demontering av Cybermite',753:'Demontering av Cyberdisc',754:'Demontering av Sectopod',
755:'Truppmina',756:'Minor är mycket effektiva mot infanteri, men också otympliga att använda.',
757:'Eleriumrobot',758:'Multiraketkastare',
759:'Det här vapnet avfyrar lätta raketer i snabb följd.{NEWLINE}>Automatsalva: 4 raketer',
760:'Raketpaket',761:'Avancerad raketkastare',
762:'Tack vare den utomjordiska optiska processorn kan den avancerade raketkastaren riktas snabbare än ursprungsmodellen och avfyra målsökande missiler.',
763:'Explosiv ammunition utlöser en kraftig detonation vid träff och skadar både fiender och omgivning.',
764:'Brandammunition avger ett lättantändligt ämne vid träff och sätter omedelbart eld på målet.',
765:'Brandammunition',766:'Explosiv ammunition',767:'Avancerade skjutvapen',
768:'Med hjälp av de senaste framstegen inom mänsklig ingenjörskonst utvecklades flera vapenkonstruktioner som ger X-Com-soldaterna större eldkraft och flexibilitet på slagfältet.',
769:'Prickskyttegevär',770:'Magasin till prickskyttegevär',771:'Magasin av legering till prickskyttegevär',
772:'Det här prickskyttegeväret med 12,7 mm kaliber är kraftfullare än ett standardgevär och mycket träffsäkert. Det är däremot svårare att använda och har låg eldhastighet.',
773:'Taktiskt prickskyttegevär',774:'Magasin till taktiskt prickskyttegevär',
775:'Högexplosivt magasin till taktiskt prickskyttegevär',776:'Magasin av legering till taktiskt prickskyttegevär',
777:'Det här tunga prickskyttegeväret offrar rörlighet för bättre precision och eldkraft.',
778:'Stormtruppsrustning',779:'STORMTRUPPSRUSTNING',
780:'Stormtruppsrustningen har ett komplext sensorsystem som ger full överblick över stridsläget.',
781:'Trasig stormtruppsrustning',782:'Reparation av stormtruppsrustning',
783:'Savannöken',784:'Berg i savannöken',785:'Taigaöken',786:'Berg i taigaöken',
787:'Stäppskog',788:'Berg i stäppskog',789:'Taigaskog',790:'UFO i urfolksmiljö',791:'Ökentempel',
792:'Stäppöken',793:'Berg i stäppöken',794:'Savannskog',795:'Berg i savannskog',
796:'Polaröken',797:'Berg i polaröken',798:'Tundraöken',799:'Berg på tundran',
}
assert set(translations)==set(range(700,800))
proposal=[];batch=[]
for i in range(700,800):
 r=rows[i];source=(r.get('source') or {}).get('other','');assert source
 proposal.append({'i':i,'key':r['key'],'source':source,'string_id':r['string_id'],'translation_id':r['translation_id'],'previous_target':(r.get('target') or {}).get('other','')})
 batch.append({'i':i,'t':translations[i]})
(D/'review-proposal-0700-0799.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=2)+'\n')
(D/'batch-0700-0799.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenXcom Mods / Final Mod Pack','Report-Msgid-Bugs-To':'https://explore.transifex.com/openxcom/openxcom/','POT-Creation-Date':'','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i in range(700,800):
 r=rows[i];po.append(polib.POEntry(msgid=r['source']['other'],msgstr=translations[i],msgctxt=r['key'],comment=f'Transifex row {i}'))
po.save(str(D/'final-mod-pack-reviewed-0700-0799.sv.po'))
# Preserve exact TM candidate evidence and require context review before reuse.
tm=polib.pofile('tools/swedish-tm/sv-transifex.po'); by={}
for e in tm:
 if e.msgstr:by.setdefault(e.msgid.casefold(),[]).append((e.msgid,e.msgstr))
matches=[]
for i in range(700,800):
 src=rows[i]['source']['other']
 for ms,mt in by.get(src.casefold(),[]):
  if translations[i].casefold()==mt.casefold():matches.append({'i':i,'source':src,'tm_source':ms,'tm_target':mt,'target':translations[i],'context_check':'Reviewed in OpenXcom item/map-label context.'})
(D/'tm-exact-matches-0700-0799.json').write_text(json.dumps(matches,ensure_ascii=False,indent=2)+'\n')
(D/'hunspell-input-0700-0799.txt').write_text('\n'.join(translations[i] for i in range(700,800))+'\n')
print('prepared',len(batch),'rows, context-matching exact TM hits',len(matches))
