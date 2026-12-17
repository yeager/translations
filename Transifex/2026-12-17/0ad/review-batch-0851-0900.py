import json,re
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());sel=rows[850:900]
fixes={
851:('”Vi tog emot ett välde som erbjöds oss och vägrade ge upp det, trots trycket från tre av de starkaste drivkrafterna: rädsla, ära och egenintresse. Det var inte vi som införde denna princip; det har alltid varit lagen att de svaga ska lyda de starka.” \\n— Tal av en atensk delegation i Sparta (Thukydides, ”Peloponnesiska krigets historia”, I, 76.2)','Corrects the awkward “föregick förebilden” and clarifies the source.'),
852:('”Han kunde skryta med att han övertog en stad av tegel och lämnade efter sig en stad av marmor.”\\n— Suetonius om Augustus många byggprojekt i Rom (”Den gudomlige Augustus”, 28.3)','Replaces the literal “hittade” and repairs the attribution.'),
853:('”Måttfullhet i allt.” \\n— Terence (”Flickan från Andros”, 61)','Uses idiomatic Swedish.'),
854:('”Lyckan står den djärve bi.” \\n— Terence i en pjäs om en framstående atensk amiral (”Phormio”, 203)','Restores the missing final punctuation and idiomatic phrasing.'),
855:('”Jag vet inte hur man stämmer en lyra eller spelar harpa, men jag vet hur man lyfter en liten och obetydlig stad till ära och storhet.” \\n— Themistokles, som försvarade sin brist på kulturell bildning (Plutarchos, ”Parallella liv”, ”Themistokles”, avsnitt 2)','Corrects the awkward literal “höjer” and “sofistikering”.'),
858:('”Pöbeln anstränger sig sällan för att ta reda på sanningen, utan godtar genast den första berättelse den får höra.” \\n— Thukydides (”Peloponnesiska krigets historia”, I, 21.3)','Uses an idiomatic construction for the source’s “accepting readily”.'),
859:('”Atens växande makt och den oro den väckte i Sparta gjorde kriget oundvikligt.” \\n— Thukydides (”Peloponnesiska krigets historia”, I, 23.6)','Corrects “larm” and removes the comma splice.'),
860:('”Krig handlar mindre om vapen än om pengar.” \\n— Thukydides (”Peloponnesiska krigets historia”, I, 83.2)','Replaces the awkward word order.'),
864:('”När spartanerna inte längre kunde springa ikapp dem anföll skärmytsarna \\[…] alla på en gång och kastade stenar, pilar och kastspjut mot närmaste fiende.” \\n— Thukydides om spartanernas nederlag vid Sphakteria (”Peloponnesiska krigets historia”, IV, 34.2)','Translates the English ethnonym and corrects the subject, verb and repeated “pilar”.'),
866:('”Soldaterna kämpar och dör för att andra ska få leva i rikedom och lyx. De kallas världens herrar utan att själva äga en enda åker.”\\n— Tiberius Gracchus, som förespråkade jordreformer till förmån för hemlösa och arbetslösa veteraner, vars jord ofta hade köpts upp medan de var på fälttåg (Plutarchos, ”Parallella liv”, ”Tiberius Gracchus”, 9.5)','Corrects the literal “stödja andra i rikedom” and the tense and “kampanj”.'),
868:('”Redo för båda alternativen.” \\n— Vergilius (”Aeneiden”, II, 61)','Corrects the imperative mistranslation.'),
869:('”Homeros och Hesiodos tillskrev sina gudar allt som är skamligt bland dödliga: stöld, äktenskapsbrott och bedrägeri.” \\n— Xenofanes (fragment 11)','Repairs the parallel list and standardizes the author’s name.'),
870:('”Om oxar, hästar och lejon hade händer och kunde måla och skapa konstverk som människor, skulle hästar måla sina gudar som hästar och oxar som oxar och avbilda gudarna med kroppar i sin egen gestalt.” \\n— Xenofanes (fragment 15)','Corrects the grammar and removes the inappropriate capitalization of “gudar”.'),
871:('”Etiopierna avbildar sina gudar som svarta och plattnästa, medan thrakerna säger att deras gudar har blå ögon och rött hår.” \\n— Xenofanes (fragment 16)','Corrects “snuvade”, a false-friend mistranslation of “snub-nosed”.'),
873:('”En klok befälhavare tar aldrig onödiga risker, utom när det på förhand står klart att han har övertaget.” \\n— Xenofon (”Ryttmästaren”, 4.13)','Restores the opening quotation mark and uses the consistent Swedish title.'),
874:('”Anfall fienden där han är som svagast, även om det är långt bort, eftersom hårt arbete är mindre farligt än att strida mot överlägsna styrkor.” \\n— Xenofon (”Ryttmästaren”, avsnitt 4.14)','Standardizes the title and smooths the source clause.'),
875:('”Han bör vara uppfinningsrik och beredd att utnyttja alla omständigheter: få en liten styrka att verka stor och en stor liten, verka frånvarande när han är nära och befinna sig inom anfallsavstånd när han är långt borta.” \\n— Xenofon (”Ryttmästaren”, avsnitt 5)','Translates the title and improves the parallel structure.'),
876:('”Människor lyder gärna den som de tror är klokare än de själva i frågor som rör deras intressen.” \\n— Xenofon (”Kyros uppfostran”, 1.6.22)','Corrects the awkward “glada över att lyda” and the title typo.'),
877:('”Under sommarens fälttåg måste generalen visa att han tål solen bättre än soldaterna; på vintern måste han visa att han tål kylan bättre. I alla slags svårigheter måste han visa att han tål umbäranden bättre. Det hjälper honom att bli omtyckt av sina soldater.” \\n— Xenofon (”Kyros uppfostran”, 1.6.25)','Removes the duplicated “svårigheter” and repairs the sentence.'),
878:('”Strider avgörs mer av soldaternas stridsmoral än av deras fysiska styrka.” \\n— Xenofon (”Kyros uppfostran”, 3.3.20)','Clarifies that “morale” means fighting spirit.'),
879:('”Låt oss inte ge dem tid att ordna ett försvar eller ens förstå att vi är människor! Vi måste framstå som en ohanterlig mardröm av sköldar, svärd, stridsyxor och spjut!” \\n— Xenofon (”Kyros uppfostran”, 4.2.22)','Recasts “uncontrollable nightmare” naturally.'),
880:('”Jag antar att ni förstår, män, att förfölja fienden, utdela slag och död, plundring, berömmelse, frihet och makt – allt detta är segerns belöningar. De fega drabbas förstås av motsatsen.” \\n— Xenofon (”Kyros uppfostran”, 7.1.13)','Corrects “prizes” and improves the list punctuation.'),
881:('”Den som vill lyckas måste vara klipsk och slug, förslagen och bedräglig, en tjuv och rövare, och överlista fienden i varje led.” \\n— Xenofon om hur man bäst får övertag över fienden (”Kyros uppfostran”, 1.6.26)','Removes the repeated “listig” and fixes “får fördelar över”.'),
883:('”Den tänkande människan hör hemma där visheten bor.” \\n— Zarathustra, grundare av zoroastrismen (”Ahunuvaiti Gatha”, yasna 30.9)','Corrects the ungrammatical literal translation.'),
884:('”Jag ber dig, rör inte vid det där.” \\n— Arkimedes till en romersk soldat som tänkte döda honom medan han studerade geometriska figurer på marken (Valerius Maximus, ”Minnesvärda gärningar och ord”, bok VIII, avsnitt 7)','Uses the Swedish form of Archimedes’s name and clarifies the setting.'),
887:('”Jag tänker överklaga till Filip – men till en nykter Filip.”\\n— En utländsk kvinna till kung Filip av Makedonien efter att ha fått en orättvis dom när han var berusad (Valerius Maximus, ”Minnesvärda gärningar och ord”, bok VI, kapitel 2)','Removes the stray semicolon and repairs the line break and sentence.'),
889:('”Den som slog sin hustru eller sitt barn lade våldsam hand på det allra heligaste.” \\n— Plutarchos (”Catos liv”, 20)','Corrects the malformed past-tense clause.'),
891:('”Jag trodde att jag gick under tillsammans med världen och att världen gick under med mig.” \\n— Plinius den yngre, som beskrev Vesuvius utbrott (brev 2: Epistulae 6.20)','Repairs the parallel structure and attribution tense.'),
892:('”Detta är en kvinnas beslutsamhet; männen får leva och vara slavar, om de så vill.” \\n— Boudicca i sitt tal mot den romerska ockupationen (Tacitus, ”Annalerna”, bok 14, kapitel 35)','Corrects the awkward “vad gäller männen, de kan”.'),
894:('”Låt dem hata mig, så länge de fruktar mig.” \\n— Caligula (Suetonius, ”De tolv kejsarnas liv”, bok 30)','Standardizes the Swedish title.'),
898:('”När störtfloder slungar stenblock beror det på deras kraft. När hökens anfall krossar bytet beror det på att den slår till i rätt ögonblick.” \\n— Sun Tzu (”Krigskonsten”, kapitel 5)','Replaces the misleading physics term “rörelsemängd” and English “timing”.'),
900:('”Ve de besegrade!” \\n— Brennus, som ifrågasatte vikten på guldlösensumman när han plundrade Rom omkring 387 f.Kr. (Livius, ”Från stadens grundläggning”, bok 5, kapitel 48)','Translates the Latin work title and improves the attribution.'),
}
review=[];changes=[]
for i,r in enumerate(sel,851):
 src=r['source'].get('other','');before=r['target'].get('other','')
 if i in fixes:after,reason=fixes[i]
 else:after=before;reason='Radgranskad rad för rad mot källtexten: betydelse, svenska, namn, skiljetecken och formatering är godtagbara.'
 after=after.replace('Plutarchus','Plutarchos').replace('Thucydides','Thukydides').replace('Xenophon','Xenofon').replace('Xenophanes','Xenofanes').replace('Herodotus','Herodotos').replace('Polybius','Polybios').replace('Thermopylae','Thermopyle').replace('”The Cavalry General”','”Ryttmästaren”').replace('”The Education of Cyrus”','”Kyros uppfostran”').replace('Cyrus uppforstran','Kyros uppfostran').replace('”The Twelve Caesars”','”De tolv kejsarnas liv”').replace('”Ab Urbe Condita”','”Från stadens grundläggning”')
 if '\\n— ' in src and '\\n— ' not in after:
  after=re.sub(r'\\\\n(?=[^\\\\])',r'\\\\n— ',after,count=1)
  if after!=before:reason+=' Restores the source em dash and standardizes the historical name form.'
 dec='change' if after!=before else 'keep';x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source':src,'before':before,'after':after,'decision':dec,'rationale':reason};review.append(x)
 if dec=='change':changes.append(x.copy())
(root/'line-review-0851-0900.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[851,900],'rows_reviewed':50,'changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source'],msgstr=x['after']);
 if '%(' in x['source']:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-0851-0900.sv.po'))
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
rb=[];patches=0
for x in changes:
 url='https://rest.api.transifex.com/resource_translations/'+x['translation_id'];g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];live=(a.get('strings') or {}).get('other','')
 if live==x['after']:
  if a.get('reviewed') is not True:p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 elif live==x['before']:
  p=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':x['after']},'reviewed':True}}},timeout=60);p.raise_for_status();patches+=1
 else:raise RuntimeError('Conflict row '+str(x['row']))
 g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=(a.get('strings') or {}).get('other','')
 if got!=x['after'] or a.get('reviewed') is not True:raise RuntimeError('Readback mismatch row '+str(x['row']))
 rows[x['row']-1]['target']={'other':got};rows[x['row']-1]['reviewed_flag']=True;rb.append({'row':x['row'],'translation_id':x['translation_id'],'before':x['before'],'after':x['after'],'readback':got,'verified':True,'patch_sent_this_script':got!=x['before'],'reviewed_flag':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-0851-0900-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(rb),'patches_sent':patches,'verified':len(rb),'reviewed_status_verified':len(rb),'changes':rb},ensure_ascii=False,indent=2)+'\n');(root/'batch-0851-targets.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'patches_sent':patches,'readback_verified':len(rb),'reviewed_status_verified':len(rb)}))
