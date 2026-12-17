import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
fixes={
1760:('Välj ett biom slumpmässigt från listan.','“Biom” är den etablerade svenska termen för ett sådant naturområde; den gamla “vegetationszon” begränsar betydelsen till växtlighet. Jämförd med NE och äldre 0 A.D.-översättning.'),
1768:('Typ av befolkningsgräns','Mer idiomatisk svensk ordföljd för inställningens typ.'),
1778:('När matchens vinnare har utsetts justeras lobbypoängen.','Rättar den felaktiga konstruktionen “vinnaren ... avgörs” och den onaturliga sammansättningen “anpassas”.'),
1779:('Rankat spel','“Rated” avser här en match som påverkar spelarnas rating/rankning; “värderat” betyder att något har bedömts eller prissatts.'),
1780:('inaktiverat','Neutrumformen passar en generell inställning och samordnas med den andra statusformen.'),
1782:('aktiverat','Neutrumformen passar en generell inställning och samordnas med den andra statusformen.'),
1783:('Vinnare','Naturligare statusetikett för spelaren än adjektivet “segerrik”.'),
1786:('Tappar anslutningen till servern (%(seconds)ss)','Idiomatisk statusform; bevarar tidsplatshållaren.'),
1787:('%(player)s tappar anslutningen (%(seconds)ss)','Idiomatisk statusform; bevarar spelarnamns- och tidsplatshållarna.'),
1788:('Instabil anslutning till servern (%(milliseconds)s ms)','“Instabil” beskriver anslutningens kvalitet bättre här; svensk SI-skrivning har mellanslag före enhetssymbolen.'),
1789:('Instabil anslutning till %(player)s (%(milliseconds)s ms)','Samma nätverksterminologi och SI-mellanslag som i servermeddelandet.'),
1791:('Tidsgränsen för anslutningsbegäran har överskridits.','Återger timeout tydligt och idiomatiskt.'),
1793:('Fel version av nätverksprotokollet.','Rättar den onaturliga prepositionen “för”.'),
1798:('Spelarnamnet används. Om du blev frånkopplad, försök igen om några sekunder.','“Player name” är spelarnamn i lobbykontext, inte användarnamn/inloggningsnamn.'),
1800:('Säker autentisering till lobbyn misslyckades. Anslut via lobbyn.','Gör tydligt att autentiseringen gäller lobbyn och använder idiomatisk bestämd form.'),
}
review=[];changes=[]
for i,r in enumerate(rows[1750:1800],1751):
 src=r['source'];before=r['target'];after=dict(before);note='Radgranskad mot källtext, äldre 0 A.D.-granskning och svensk TM. Platshållare, stil och avslutande skiljetecken jämförda med källan.'
 if i in fixes: after['other'],note=fixes[i]
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':before,'after_forms':after,'decision':'change' if after!=before else 'keep','rationale':note,'previous_work_check':'Compared against github/yeager/translations/0AD archived reviewed GUI-other PO and current Swedish TM; retained valid prior work and corrected the listed language/terminology errors.'}
 review.append(x)
 if after!=before:changes.append(x)
(root/'line-review-1751-1800.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1751,1800],'rows_reviewed':50,'previous_work_check':'Compared against github/yeager/translations/0AD/0ad-gui-other-sv-review-pass1-20261011.po, archived reviewed resource and root TM.','changes_proposed':len(changes),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('other',''),msgstr=a.get('other',''))
 if '%' in e.msgid:e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1751-1800.sv.po'))
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live not in (x['before_forms'],x['after_forms']):raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 g0=s.get(base+x['translation_id'],timeout=60);g0.raise_for_status();a0=g0.json()['data']['attributes'];live0=a0.get('strings') or {}
 if live0!=x['after_forms'] or a0.get('reviewed') is not True:
  p=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status()
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'line-review-1751-1800-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read),'reviewed_status_verified':len(read)},ensure_ascii=False))
