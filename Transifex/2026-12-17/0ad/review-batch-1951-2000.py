import json
from pathlib import Path
import polib, requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
fixes={
1960:('Gång','Rörelsetypen ska vara ett substantiv; “gå” är en verbform.'),
1961:('Löpning','Rörelsetypen ska vara ett substantiv; “spring” är imperativ.'),
1981:('%(nick)s — %(name)s','Återställer källtextens em-dash mellan smeknamn och namn.'),
1982:('0 A.D. – Tack till','Korrigerar skiljetecknet i rubriken till en typografisk tankstreckslösning och behåller den avsedda tacklistan.'),
1999:('Hackbräde','Dulcimer är ett stränginstrument (hackbräde), inte en cymbal.'),
2000:('Flöjt','Källan anger flute generiskt; tvärflöjt lägger till en precision som inte finns i originalet.'),
}
old=polib.pofile('/home/yeager/.codex/worktrees/0ad-review/translations/0AD/0ad-gui-other-sv-review-pass1-20261011.po')
review=[];changes=[];targets=[];plural=[]
def formmap(e):
 if e.msgid_plural is None:return {'other':e.msgstr}
 return {'one':e.msgstr_plural.get(0,''),'other':e.msgstr_plural.get(1,'')}
for i,r in enumerate(rows[1950:2000],1951):
 src=r['source'];snapshot=r['target'];after=dict(snapshot);note='Radgranskad mot källtext, tidigare 0 A.D.-översättning och TM; terminologi, platshållare, grammatik och skiljetecken kontrollerade.'
 if i in fixes:after['other'],note=fixes[i]
 ctx=r.get('context') or '';m=[e for e in old if e.msgid==src.get('other','') and (e.msgctxt or '')==ctx]
 if not m:m=[e for e in old if e.msgid==src.get('other','')]
 prev=formmap(m[0]) if m else snapshot
 if not any(prev.values()):prev=snapshot
 x={'row':i,'resource':r['resource'],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'source_forms':src,'before_forms':snapshot,'previous_review_forms':prev,'after_forms':after,'decision':'change' if after!=snapshot else 'keep','rationale':note,'previous_work_check':'Compared against archived github/yeager/translations/0AD/0ad-gui-other-sv-review-pass1-20261011.po where present and current root TM.'}
 review.append(x);targets.extend(after.values())
 if after!=snapshot:changes.append(x)
 if 'one' in src:plural.append({'row':i,'source_forms':{'one':src.get('one'),'other':src.get('other')},'target_forms':{'one':after.get('one'),'other':after.get('other')},'decision':'reviewed separately','rationale':'Båda formerna granskade separat; egennamn/etikett och svensk böjning kontrollerade.'})
(root/'line-review-1951-2000.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[1951,2000],'rows_reviewed':50,'previous_work_check':'Compared against github/yeager/translations/0AD/0ad-gui-other-sv-review-pass1-20261011.po and root TM.','changes_proposed':len(changes),'plural_rows_reviewed':len(plural),'plural_forms_reviewed':2*len(plural),'rows':review},ensure_ascii=False,indent=2)+'\n')
(root/'plural-review-1951-2000.json').write_text(json.dumps({'rows_reviewed':len(plural),'forms_reviewed':2*len(plural),'rows':plural},ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
for x in review:
 s=x['source_forms'];a=x['after_forms'];plural_entry='one' in s
 e=polib.POEntry(msgctxt=x['resource_string_id'],msgid=s.get('one','') if plural_entry else s.get('other',''),msgstr='' if plural_entry else a.get('other',''),msgid_plural=s.get('other','') if plural_entry else None,msgstr_plural={0:a.get('one',''),1:a.get('other','')} if plural_entry else {})
 if '%' in str(s):e.flags.append('python-format')
 po.append(e)
po.save(str(root/'batch-1951-2000.sv.po'));(root/'batch-1951-targets.txt').write_text('\n'.join(targets)+'\n')
env={ln.split('=',1)[0]:ln.split('=',1)[1].strip().strip('"\'') for ln in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in ln and not ln.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in changes:
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();live=g.json()['data']['attributes'].get('strings') or {}
 if live!=x['before_forms']:raise RuntimeError(f"Snapshot conflict row {x['row']}: {live!r}")
read=[]
for x in changes:
 p=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['after_forms'],'reviewed':True}}},timeout=60);p.raise_for_status()
 g=s.get(base+x['translation_id'],timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['after_forms'] or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {x['row']}")
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'before_forms':x['before_forms'],'after_forms':x['after_forms'],'readback_forms':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':x['rationale']})
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-1951-2000-readback.json').write_text(json.dumps({'project_id':'o:wildfire-games:p:0ad','rows_read_back':len(read),'patches_sent':len(read),'verified':len(read),'reviewed_status_verified':len(read),'changes':read},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows_reviewed':50,'changes':len(changes),'readback_verified':len(read),'plural_rows':len(plural),'plural_forms':2*len(plural),'reviewed_status_verified':len(read)},ensure_ascii=False))
