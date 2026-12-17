import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
fixes={
1801:('Fel: Servern kunde inte tilldela ett unikt klient-ID.','“Tilldela” är idiomatiskt för en server som ger en klient en unik identifierare.'),
1802:('Fel: Klientkommandona var redo för en oväntad spelomgång.','“Redo” är idiomatiskt här; “speldrag” passar inte en RTS-simuleringsomgång.'),
1803:('Fel: Klienten simulerade en oväntad spelomgång.','Rättar adjektivböjningen: “oväntad spelomgång”.'),
1805:('Kunde inte hitta en ledig port för enet-STUN-klienten.','Sammansätter det tekniska namnet och huvudordet enligt svensk skrivning.'),
1807:('Olika versioner av spelmotorn eller olika moddar har lästs in.','Använder den svenska termen “moddar” och återger båda alternativa orsakerna idiomatiskt.'),
1810:('Om du inte redan har gjort det, försök att ansluta igen och prova med andra värdar.\nOm problemet kvarstår eller återkommer regelbundet kan du läsa utförlig vägledning och felsökningssteg på den officiella FAQ-sidan.','Rättar “besök den officiella Vanliga frågor” och gör rådet på naturlig svenska; styckebrytningen bevaras.'),
1811:('Olika spelmotorversioner har upptäckts: klientens version %(clientMismatch)s, serverns version %(serverMismatch)s','Rättar agent och ordföljd; behåller båda versionsplatshållarna.'),
1812:('Olika moddar är aktiverade eller så är de aktiverade i olika ordning. Klientmodd: \'%(clientMismatch)s\' Servermodd: \'%(serverMismatch)s\'','Använder etablerad svensk term och idiomatisk samordning; platshållare och citattecken bevaras.'),
1814:('Anslutningen till servern bröts.','Naturlig svensk motsvarighet till “lost connection”.'),
1818:('Visa vanliga frågor','Naturlig knapptext; “Öppna Vanliga frågor” är en felaktig titel-/bestämdhetskonstruktion.'),
1820:('Endast värden kan kasta ut klienter!','“Kasta ut” är idiomatiskt för borttagning från spel/lobby.'),
1821:('Offline-spel! Det går inte att kasta ut eller stänga av spelare.','Gör den opersonliga engelska instruktionen till en fullständig svensk mening.'),
1822:('Offline-spel! Det finns inga åskådare att kasta ut eller stänga av.','Återger frånvaron av åskådare naturligt och använder idiomatiskt “kasta ut”.'),
1836:('En karta med ett förutbestämt landskap och ett förutbestämt antal spelare. Välj fritt bland övriga spelinställningar.','Rättar den saknade bestämningen före “antal” och använder naturlig ordföljd.'),
1838:('Skapa en unik karta med en ny resursfördelning varje gång. Välj antal spelare och lag fritt.','Återför källans “freely” i instruktionen.'),
}
old=polib.pofile('/home/yeager/.codex/worktrees/0ad-review/translations/0AD/0ad-gui-other-sv-review-pass1-20261011.po')
review=[];changes=[];targets=[]
for i,r in enumerate(rows[1800:1850],1801):
 src=r['source'];before=r['target'];after=dict(before);note='Radgranskad mot källtext, tidigare 0 A.D.-granskning och svensk TM. Platshållare, grammatik, terminologi och skiljetecken jämförda.'
 if i in fixes:after['other'],note=fixes[i]
 ctx=r.get('context') or '';m=[e for e in old if e.msgid==src.get('other','') and (e.msgctxt or '')==ctx]
 if not m:m=[e for e in old if e.msgid==src.get('other','')]
 prev={'other':m[0].msgstr} if m else before
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':prev,'snapshot_before_forms':before,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':note,'previous_work_check':'Compared against archived github/yeager/translations/0AD/0ad-gui-other-sv-review-pass1-20261011.po and current root TM.'}
 review.append(x);targets.extend(after.values())
 if after!=before:changes.append(x)
(root/'line-review-1801-1850.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1801,1850],'rows_reviewed':50,'previous_work_check':'Compared with github/yeager/translations/0AD/0ad-gui-other-sv-review-pass1-20261011.po and root TM.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=x['source_forms'].get('other',''),msgstr=x['after_forms'].get('other',''))
 if '%' in e.msgid:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1801-1850.sv.po'));(root/'batch-1801-targets.txt').write_text('\n'.join(targets)+'\n')
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['snapshot_before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 p=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status()
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1801-1850-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read),'reviewed_status_verified':len(read)},ensure_ascii=False))
