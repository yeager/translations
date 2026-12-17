import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text());sel=rows[700:750]
fixes={
701:('”Om jag har gjort något ädelt är det ett tillräckligt minnesmärke; om jag inte har gjort det bevarar inga statyer i världen mitt minne.” \\n— Agesilaus II av Sparta (Plutarchus, ”Moralia”, ”Spartanska tänkespråk”, 215a)','Removes an unnecessary comma and repairs the conditional reference to the preceding action.'),
702:('”Spartanerna frågar inte hur många de är, utan var fienden finns.” \\n— Agis II av Sparta (Plutarchus, ”Moralia”, ”Spartanska tänkespråk”, 215d)','Makes the elliptical question natural in Swedish.'),
703:('”Gråt inte över mig. Jag lider orättvist, men är lyckligare lottad än mina mördare.” \\n— Agis IV av Sparta när han såg en av sina bödlar gråta (Plutarchus, ”Parallella liv”, ”Agis”, avsnitt 20)','Repairs the comma splice and uses idiomatic Swedish.'),
704:('”Endast sex och sömn får mig att inse att jag är dödlig.” \\n— Alexander den store (Plutarchus, ”Parallella liv”, ”Alexander”, avsnitt 22)','Replaces the awkward literal “ensam” construction.'),
705:('”Det är mycket underdånigt att leva i lyx, men kungligt att slita hårt. \\[…] Vet du inte att målet med erövring är att undvika de besegrades laster och svagheter?” \\n— Alexander den store (Plutarchus, ”Parallella liv”, ”Alexander”, avsnitt 40)','Recasts the unnatural “servilt” phrasing and streamlines the final clause.'),
706:('”Ärofulla är gärningarna hos dem som arbetar och riskerar faror. Det är glädjande att leva tappert och dö med odödlig ära.” \\n— Alexander den store, till sina trupper (Arrian, ”Alexander den stores fälttåg”, 5.26)','Corrects the literal “genomgår arbete” and fixes the attribution syntax.'),
707:('”Jag anser att en modig människa aldrig saknar mödor, så länge de leder till ärofulla bedrifter.” \\n— Alexander den store, till sina trupper (Arrian, ”Alexander den stores fälttåg”, 5.26)','Recasts the awkward literal rendering of “there is no end to labors”.'),
711:('”Skriftliga lagar är som spindelnät: de fångar visserligen de svaga och fattiga, men slits sönder av de rika och mäktiga.” \\n— Anacharsis (Plutarchus, ”Parallella liv”, ”Solon”, avsnitt 5)','Corrects the typo “Skrifta” and improves the sentence structure.'),
712:('”Agoran är en plats där män brukar lura varandra och bete sig girigt.” \\n— Anacharsis, en skytisk filosof som reste till Grekland (Diogenes Laertius, ”Filosofernas liv och läror”, ”Anacharsis”, avsnitt 5)','Corrects the author-name typo and mistranslated “covetously”.'),
713:('”Det var inte genom att bruka fälten, utan genom att värna om oss själva, som vi fick dem.” \\n— Anaxandridas II av Sparta (Plutarchus, ”Moralia”, ”Spartanska tänkespråk”, 217a)','Corrects the mistranslated contrast and restores the causal structure.'),
714:('”Stater går under när de inte kan skilja goda människor från onda.” \\n— Antisthenes (Diogenes Laertius, ”Filosofernas liv och läror”, ”Antisthenes”, avsnitt 5)','Uses idiomatic Swedish for states being doomed.'),
715:('”Räven kan många knep, igelkotten bara ett enda bra.” \\n— Archilochus (fragment 201)','Completes the elliptical comparison naturally.'),
716:('”Ge mig en plats att stå på, så ska jag rubba världen.” \\n— Arkimedes, om användningen av hävstången (Diodorus Siculus, ”Historiska biblioteket”, fragment ur bok XXVI, avsnitt 18)','Uses the established Swedish name and idiomatic phrasing.'),
719:('”Lycka förutsätter fritid, för vi arbetar för att få fritid och för krig för att leva i fred.” \\n— Aristoteles (”Den nikomachiska etiken”, X. 1177b.4)','Corrects the false implication that people are busy having leisure.'),
721:('”Både oligarken och tyrannen misstror folket och berövar det därför dess vapen.” \\n— Aristoteles (”Politik”, V. 1311a.11)','Corrects the author-name typo and pronoun agreement.'),
722:('”Filosofin har lärt mig att frivilligt göra det som andra bara gör av rädsla för lagen.” \\n— Aristoteles (Diogenes Laertius, ”Filosofernas liv och läror”, ”Aristoteles”, avsnitt 20)','Rewrites the ungrammatical and misleading literal construction.'),
723:('”Jag anser den som övervinner sina begär modigare än den som besegrar sina fiender, för den svåraste segern är segern över en själv.” \\n— Aristoteles (Stobaeus, ”Florilegium”, 223)','Improves idiom and clarifies the reflexive comparison.'),
724:('”Alexander själv, plågad av törst, ledde ändå armén till fots trots stor smärta och möda \\[…]. Då fann några lättbeväpnade soldater \\[…] vatten \\[…], hällde det i en hjälm och bar det till honom. Han tog emot det, tackade männen som kommit med det och hällde genast ut vattnet inför allas åsyn.” \\n— Arrian om Alexanders marsch genom Gedrosienöknen (”Alexander den stores fälttåg”, 6.26)','Improves the long passage’s syntax and restores the omitted attribution dash.'),
725:('”Han \\[Alexander] stötte spjutet i Mithridates ansikte och kastade honom till marken. Sedan slog Rhoesaces \\[en perser] honom \\[…] i huvudet med sitt svärd. \\[…] Alexander kastade även honom till marken och stötte lansen genom hans bröstharnesk och in i bröstet. Sphithridates \\[en perser] hade redan höjt svärdet bakom Alexander när Clitus \\[…] högg av hans arm.” \\n— Arrian om slaget vid Granikos (”Alexander den stores fälttåg”, 1.15)','Restores an escaped bracket, includes the omitted wound detail and improves the Swedish action verbs.'),
726:('”Låt var och en påminna sina efterkommande om att också de är soldater, som inte får överge sina förfäders led eller retirera av feghet.” \\n— Aspasia (Platon, ”Menexenos”, 246b)','Replaces the biological-sounding “avkomlingar” with “efterkommande”.'),
727:('”Quintilius Varus, ge mig tillbaka mina legioner!” \\n— Augustus, efter att tre legioner hade förintats i slaget vid Teutoburgerskogen (Suetonius, ”Den gudomlige Augustus”, avsnitt 23)','Corrects the awkward passive sequence and uses consistent Swedish reference wording.'),
728:('”När jag var nitton år gammal reste jag på eget initiativ och på egen bekostnad en armé, med vilken jag befriade staten från en fraktions tyranni.” \\n— Augustus i sin självbiografi (”Den gudomlige Augustus gärningar”, avsnitt 1)','Replaces “på mitt nittonde år” and “skapade en armé” with idiomatic Swedish.'),
729:('”Jag förde krig, både inbördeskrig och krig mot främmande folk, över hela världen till sjöss och på land. När jag segrade skonade jag alla medborgare som bad om nåd. De främmande folk som kunde benådas utan fara föredrog jag att rädda framför att förgöra.” \\n— Augustus i sin självbiografi (”Den gudomlige Augustus gärningar”, avsnitt 3)','Corrects “när jag vann” and clarifies the relation between the nations and safe pardon.'),
730:('”Välj efter noggrant övervägande vilken väg du ska ta. När du väl har valt, håll fast vid den.” \\n— Bias från Priene (Diogenes Laertius, ”Filosofernas liv och läror”, ”Bias”, avsnitt 5)','Recasts the literal “course” as a natural Swedish metaphor.'),
732:('”Han skaffade sig inte en förmögenhet; det var förmögenheten som lade beslag på honom.” \\n— Bion från Borysthenes, om en rik snåljåp (Diogenes Laertius, ”Filosofernas liv och läror”, ”Bion”, avsnitt 50)','Corrects the grammatical error “en förmögen snålhet” and restores the quote’s meaning.'),
733:('”Ve de besegrade!” \\n— Brennus, gallisk hövding som intog Rom (med undantag för en garnison på Capitolium). När Camillus kom från Veji och belägrade honom förhandlade Brennus om att dra sig tillbaka mot 1 000 pund guld. Han använde falska vikter och lade sitt svärd på vågskålen när romarna protesterade (Polybius, ”Historier”, II. 18)','Corrects the awkward account, translates “Capitoline Hill” and clarifies the pronouns.'),
734:('”Rån, massakrer och plundring kallar de \\[romarna] bedrägligt för imperium; de skapar ödemark och kallar det fred.” \\n— Calgacus, kaledonisk hövding i ett tal före slaget vid Mons Graupius (Tacitus, ”Agricola”, 30)','Translates the English bracketed text and improves the source syntax.'),
735:('”Låt en tjuv fånga en tjuv.” \\n— Callimachus (”Epigram”, 44)','Uses the idiomatic Swedish expression.'),
740:('”Vi vek inte tillbaka, utan gav våra liv för att rädda Grekland när dess öde hängde på en skör tråd.” \\n— Korintisk gravskrift över de stupade i perserkrigen (Plutarchus, ”Moralia”, ”Om Herodotos illvilja”, 870e)','Corrects grammatical gender and the literal “rakknivsegg”.'),
741:('”Då flödade blodet verkligen, för de två slaglinjerna stod så tätt att sköld slog mot sköld och soldaterna stötte svärden i varandras ansikten. De svaga och fega kunde inte dra sig tillbaka; man mot man kämpade de som i envig.” \\n— Curtius Rufus om slaget vid Issos (”Alexander den stores historia”, III. 11.5)','Replaces the awkward “körde sina svärd” and anglicism “singelstrider”.'),
742:('”Jag är Kyros, som vann riket åt perserna. Missunna mig därför inte den lilla jordplätt som täcker mina ben.” \\n— Kyros den stores gravskrift (Plutarchus, ”Parallella liv”, ”Alexander”, avsnitt 69)','Improves idiom and replaces a literal “bit jord”.'),
745:('”Den fattige blir rik genom att nöja sig med lite.” \\n— Demokritos (fragment)','Uses natural Swedish for “by desiring little”.'),
746:('”Det är svårt att styras av någon som är sämre än en själv.” \\n— Demokritos (fragment)','Corrects the mistranslation of a person as one’s own inferiority.'),
747:('”Fysisk styrka är ädel bara hos boskap; hos människor är karaktärsstyrka det ädla.” \\n— Demokritos (fragment)','Repairs the comma splice and improves the contrast.'),
748:('”Det är omöjligt att bygga varaktig makt på orättvisa, mened och förräderi.” \\n— Demosthenes i ett av sina många tal mot den växande makten hos Filip II av Makedonien (”Olynthiac II”, 10)','Corrects “uppresande”, which incorrectly suggests a rebellion.'),
}
review=[];changes=[]
for i,r in enumerate(sel,701):
 src=r['source'].get('other','');before=r['target'].get('other','')
 if i in fixes:after,reason=fixes[i]
 else:
  after=before.replace('\\nAgesilaus','\\n— Agesilaus').replace('\\nAgis','\\n— Agis').replace('\\nAlexander','\\n— Alexander').replace('\\nAnacharsis','\\n— Anacharsis').replace('\\nAnaxandridas','\\n— Anaxandridas').replace('\\nAntisthenes','\\n— Antisthenes').replace('\\nArchilochus','\\n— Archilochus').replace('\\nArist','\\n— Arist').replace('\\nArrian','\\n— Arrian').replace('\\nAspasia','\\n— Aspasia').replace('\\nAugustus','\\n— Augustus').replace('\\nBias','\\n— Bias').replace('\\nBion','\\n— Bion').replace('\\nBrennus','\\n— Brennus').replace('\\nCalgacus','\\n— Calgacus').replace('\\nCallimachus','\\n— Callimachus').replace('\\nCato','\\n— Cato').replace('\\nCorinthian','\\n— Corinthian').replace('\\nCurtius','\\n— Curtius').replace('\\nCyrus','\\n— Cyrus').replace('\\nDarius','\\n— Darius').replace('\\nDemocrit','\\n— Democrit').replace('\\nDemosthenes','\\n— Demosthenes').replace('\\nDiodoros','\\n— Diodoros')
  reason='Restores the source em dash and spacing before the author attribution.' if after!=before else 'Radgranskad rad för rad mot källtexten: betydelse, svenska, namn, skiljetecken och formatering är godtagbara.'
 # Add missing attribution dash to edited quotations with special wording as well.
 if i in fixes and i!=733 and '\\n— ' not in after and '\\n' in after: after=after.replace('\\n','\\n— ',1)
 dec='change' if after!=before else 'keep'
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':dec,'rationale':reason};review.append(x)
 if dec=='change':changes.append(x.copy())
(root/'line-review-0701-0750.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[701,750],'rows_reviewed':50,'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after']);
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0701-0750.sv.po'))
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
(root/'line-review-0701-0750-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(rb),'patches_sent':patches,'verified':len(rb),'reviewed_status_verified':len(rb),'changes':rb},ensure_ascii=False,indent=2)+'\n')
(root/'batch-0701-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'patches_sent':patches,'live_readbacks':len(rb),'reviewed_status_verified':len(rb)}))
