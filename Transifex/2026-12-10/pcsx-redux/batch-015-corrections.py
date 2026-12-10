import json,time
from pathlib import Path
import requests,polib
import xml.etree.ElementTree as ET
D=Path(__file__).parent
rows=json.loads((D/'batch-015-reviewed.json').read_text())
fixes={
 '85b7333253d4260f5c3a6aed2dfa3eb4':('Rensa PPF-korrigeringar','Källkoden visar att knappen rensar PPF-korrigeringar i ISO-bilden; undvik den anglicism svlang markerade.'),
 '8b0b7c1cc3c65e07cfaf5ee956fb5913':('SBI-fil inläst: %s.\n','Bevarar källans kolon och uttrycker inläsningsstatus idiomatiskt.'),
 '8e3de926beafb18b74ae147881bc7bd2':('GDB-server: avvisar en brytpunkt vid %08x eftersom felsökaren är inaktiverad (använd -debugger)\n','Bevarar källans kolon och felorsak, samt adressplatshållare, kommandoflagga och radbrytning.'),
}
token=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
base='https://rest.api.transifex.com/resource_translations/'
for r in rows:
 key=r['translation_id'].split(':s:')[-1].split(':l:')[0]
 if key not in fixes:continue
 new,note=fixes[key];u=base+r['translation_id']
 q=s.get(u,timeout=60);q.raise_for_status();d=q.json()['data'];old=(d['attributes'].get('strings') or {}).get('other','')
 if old!=r['target_new']:raise SystemExit('Unexpected live value '+r['translation_id'])
 payload={'data':{'id':r['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':new}}}}
 q=s.patch(u,json=payload,timeout=60);q.raise_for_status();time.sleep(.25)
 q=s.get(u,timeout=60);q.raise_for_status();d=q.json()['data'];got=(d['attributes'].get('strings') or {}).get('other','')
 if got!=new:raise SystemExit('Correction readback mismatch '+r['translation_id'])
 r['target_new']=new;r['note'] += ' Korrigerad efter slutlig QA: '+note
 rb=json.loads((D/'batch-015-readback.json').read_text());item=next(x for x in rb['rows'] if x['translation_id']==r['translation_id']);item['target_after']=new;item['correction_verified']=True;item['reviewed_flag']=d['attributes'].get('reviewed',False);item['proofread_flag']=d['attributes'].get('proofread',False)
 (D/'batch-015-readback.json').write_text(json.dumps(rb,ensure_ascii=False,indent=2)+'\n')
(D/'batch-015-reviewed.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
targets='\n'.join(r['target_new'] for r in rows)+'\n';(D/'batch-015-targets.txt').write_text(targets);(D/'batch-015-plain.txt').write_text(targets)
# Update batch PO and the full catalog PO.
bp=polib.pofile(str(D/'batch-015-reviewed.sv.po'))
for r in rows:
 e=next(e for e in bp if e.msgid==r['source']);e.msgstr=r['target_new']
bp.save(str(D/'batch-015-reviewed.sv.po'))
fp=polib.pofile(str(D/'pcsx-redux-sv-reviewed-20261210.po'))
for r in rows:
 e=next(e for e in fp if e.msgctxt==r['translation_id']);e.msgstr=r['target_new']
fp.save(str(D/'pcsx-redux-sv-reviewed-20261210.po'))
livep=D/'live-rows.json';live=json.loads(livep.read_text());idx={x['translation_id']:x for x in live}
for r in rows:idx[r['translation_id']]['target']=r['target_new']
livep.write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
# TMX target updates by stable translation ID.
root=Path(__file__).resolve().parents[4];tm=root/'tools/swedish-tm/sv-transifex-pcsx-redux-reviewed-20261210.tmx';tree=ET.parse(tm);body=tree.getroot().find('body');ns={'xml':'http://www.w3.org/XML/1998/namespace'}
for r in rows:
 tu=next((x for x in body if x.findtext("prop[@type='x-transifex-id']")==r['translation_id']),None)
 if tu is None:raise SystemExit('Missing batch TMU '+r['translation_id'])
 tu.find("tuv[@xml:lang='sv']",ns).find('seg').text=r['target_new']
ET.indent(tree,space='  ');tree.write(tm,encoding='utf-8',xml_declaration=True)
print('CORRECTIONS_READ_BACK=3')
