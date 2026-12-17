import json
from pathlib import Path
import polib,requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());review=[];changes=[]
fixes={
1552:('Läs och godkänn integritetspolicyn.','Removes unnecessary “Vänligen” from a concise UI instruction.'),
1557:('Anslut till spellobbyn','Uses the established Swedish term for the multiplayer lobby.'),
1563:('Tack för att du har installerat 0\u00a0A.D.! Här får du en kort översikt över funktionerna i spelets ofullständiga alfaversion, som fortfarande är under utveckling.','Repairs the awkward list of adjectives and joins the compound “alfaversion”.'),
1565:('Tryck på Alt + Enter för att växla mellan helskärmsläge och fönsterläge. I fönsterläge kan du ändra storlek på fönstret. Om spelet går långsamt kan du ändra några inställningar i alternativfönstret. Prova att stänga av ”Högkvalitativa vatteneffekter” och ”Skuggor”.','Adds the omitted options window and improves the order of instructions; retains the actual option labels.'),
1567:('Kontrollerna och spelupplägget känns igen av den som har spelat traditionella realtidsstrategispel (RTS). Många funktioner saknas fortfarande och spelets värden är dåligt balanserade – du får nog vänta till betaversionen innan spelet fungerar bra.','Corrects adjective agreement, compound spelling, awkward “saknade funktioner” and dash punctuation.'),
1571:('• Högerklicka för att beordra enheterna att gå till målet','Corrects singular “enheten” where the source says units and clarifies the order.'),
1574:('• Zooma med mushjulet eller med snabbtangenterna ”hotkey.camera.zoom.in” och ”hotkey.camera.zoom.out”','Clarifies that the identifiers are hotkeys and preserves them exactly.'),
1577:('• [font="sans-bold-14"]Enspelarläge[font="sans-14"] – Spela en fri match eller spela mot en eller flera datorstyrda spelare (AI). Standardmotståndaren Petra är under utveckling och kanske inte känner till alla nya funktioner än, men du kan ändå spela med den eller mot den.','Uses a natural mode label, replaces the awkward “sandlådespel” and clarifies the AI reference.'),
1578:('• [font="sans-bold-14"]Flerspelarläge[font="sans-14"] – Spela mot mänskliga motståndare över internet.','Uses the established Swedish term for this game mode.'),
1579:('För att starta en flerspelarmatch väljer en spelare ”Värdspel”. Spelet använder UDP-port 20595, så värden måste konfigurera NAT, brandvägg och liknande så att trafiken tillåts. De andra spelarna väljer sedan ”Gå med i spelet” och anger värdens IP-adress.','Improves the menu instruction and replaces “etc.” with idiomatic Swedish while preserving the port and required connection setup.'),
1583:('• [font="sans-bold-14"]Slumpmässig karta[font="sans-14"] – En karta som genereras automatiskt av ett skript','Corrects “generats” and preserves the source’s dash.'),
1584:('• [font="sans-bold-14"]Scenariokarta[font="sans-14"] – En karta som skapats av kartskapare och har förutbestämda civilisationer','Replaces the English job title “kartdesigners” and improves the sentence.'),
1585:('• [font="sans-bold-14"]Skärmytslingskarta[font="sans-14"] – En karta som skapats av kartskapare, men där du kan välja civilisationer','Uses natural Swedish and makes the player’s choice explicit.'),
1586:('Du kan sedan filtrera kartorna ytterligare. Standardkartorna går i allmänhet att spela på. På sjökartor går det inte att nå alla motståndare landvägen. Demokartor används för testning och är i allmänhet inte lämpliga att spela på. Filtret ”Alla kartor” visar samtliga kartor i en lista.','Clarifies how naval maps differ and removes the added “development” purpose absent from source.'),
1587:('Till sist väljer du inställningar. På slumpkartor kan du bland annat välja antal spelare och kartstorlek. I scenarier kan du bara välja vem som styr respektive spelare, vilket avgör var spelaren börjar på kartan. Du kan välja en mänsklig spelare, en AI eller ingen alls (då står motståndaren stilla).','Corrects “inkluderas”, improves the scenario assignment explanation and removes unnecessary future tense.'),
1588:('När du är redo att starta klickar du på knappen ”Starta spelet”.','Reorders the instruction into natural Swedish.'),
1590:('Du kan ändra snabbtangenterna under [font="sans-bold-14"]Inställningar > Snabbtangenter[font="sans-14"] som du vill.','Uses idiomatic Swedish and the definite form for the setting.'),
1591:('[font="sans-bold-14"]Programövergripande[font="sans-14"]','Uses the established Swedish compound for a program-wide category.'),
1592:('  hotkey.exit – Avsluta spelet direkt utan att fråga om bekräftelse','Makes the action explicit and natural.'),
1593:('  hotkey.togglefullscreen – Växla mellan helskärmsläge och fönsterläge','Uses the same full mode names as the manual above.'),
1594:('  hotkey.console.toggle – Visa eller dölj konsolen','Clarifies what toggling the console does.'),
1595:('  hotkey.fps.toggle – Visa eller dölj bildruträknaren (FPS)','Uses the correct term for a frame counter.'),
1596:('  hotkey.profile.toggle – Visa eller dölj realtidsprofileringen (bläddra mellan informationsvyerna)','Clarifies the action and what cycles through.'),
1597:('  hotkey.profile.save – Spara aktuella profileringsdata i ”logs/profile.txt”','Uses natural Swedish and preserves the file path exactly.'),
1598:('  hotkey.screenshot – Ta en skärmbild i PNG-format. När filen har sparats visas sökvägen i gränssnittets övre vänstra hörn. Du hittar den också i konsolen eller loggfilerna om du inte hann se den.','Clarifies the image and file path; repairs the awkward “hörnet uppe till vänster i fönstret” and “om du missade den där”.'),
1599:('  hotkey.bigscreenshot – Ta en extra stor skärmbild (6400×4800 bildpunkter) i BMP-format. När filen har sparats visas sökvägen i gränssnittets övre vänstra hörn. Du hittar den också i konsolen eller loggfilerna om du inte hann se den.','Uses a natural size description and improves the file-location instructions.'),
1600:('  hotkey.tab.next – Gå till nästa flik','Uses idiomatic Swedish for changing tabs.'),
}
for i,r in enumerate(rows[1550:1600],1551):
 src=r['source'];before=r['target'];after=before.copy(); rationale='Radgranskad mot källtext, tidigare granskad manual i github/yeager/translations och svensk TM; grammatik, register, markup, genvägar och skiljetecken kontrollerade.'
 if i in fixes:value,rationale=fixes[i];after={'other':value}
 review.append({'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':rationale,'previous_work_check':'Compared against archived reviewed 0 A.D. manual PO; shared manual translations were reviewed critically and new defects corrected.'})
 if after!=before:changes.append(review[-1])
(root/'line-review-1551-1600.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1551,1600],'rows_reviewed':50,'previous_work_check':'Compared with github/yeager/translations/0AD/0ad-manual-sv-reviewed-20261011.po and current 0 A.D. TM.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];pl='one' in s;e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if pl else s.get('other',''),msgstr='' if pl else a.get('other',''),msgid_plural=s.get('other','') if pl else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if pl else {})
 if '%' in str(s):e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1551-1600.sv.po'))
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 u=base+x['translation_id'];g=s.get(u,timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 u=base+x['translation_id'];p=s.patch(u,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status();g=s.get(u,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1551-1600-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n');(root/'batch-1551-targets.txt').write_text('\n'.join(v for x in review for v in x['after_forms'].values())+'\n');print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read)}))
