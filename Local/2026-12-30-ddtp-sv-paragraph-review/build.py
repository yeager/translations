from pathlib import Path
import json,glob,textwrap,polib
root=Path(__file__).resolve().parent
workspace=root.parent
triage=json.loads((workspace/'DDTP-signed-qa-triage.json').read_text())
wanted={x['package']:x for x in triage['findings'] if x['status']=='source_compared_submission_held'}
translations={
 'gcc-17':('GNU:s C-kompilator','Detta är GNU:s C-kompilator, en optimerande kompilator för C som är förhållandevis portabel.'),
 'php8.6-imagick':('Tillhandahåller ett gränssnitt till ImageMagick-biblioteket','Imagick är en inbyggd PHP-utökning för att skapa och ändra bilder med ImageMagick-API:t.'),
 'clamav-doc':('Antivirusverktyg för Unix – dokumentation','Clam AntiVirus är en uppsättning antivirusverktyg för Unix. Programvaran är främst avsedd för integrering med e-postservrar och genomsökning av bilagor. Paketet clamav-daemon innehåller en flexibel och skalbar flertrådad demon, paketet clamav en kommandoradsskanner och paketet clamav-freshclam ett verktyg för automatisk uppdatering via internet. Programmen bygger på libclamav, som även annan programvara kan använda.\n\nDet här paketet innehåller dokumentationen för ClamAV-sviten.')
}
records={}
for f in (workspace/'.ddtp-signed-qa'/triage['release_sha256']).glob('DDTP-signed-qa-inventory-*.json'):
 if any(x in f.name for x in ['alla-granskningar','lint','sources']):continue
 data=json.loads(f.read_text())
 if not isinstance(data,list):continue
 for row in data:
  k=row.get('package')
  if k in wanted and row.get('source_sha256')==wanted[k]['source_sha256'] and row.get('release_sha256')==triage['release_sha256']:
   records[k]=row
assert set(records)==set(translations)==set(wanted)
def unwrap(s):
 return '\n\n'.join(' '.join(p.split()) for p in s.strip().split('\n .\n'))
def ddtp(s):
 return '\n .\n'.join(textwrap.fill(p,width=73,initial_indent=' ',subsequent_indent=' ') for p in s.split('\n\n'))+'\n'
out=[]
po=polib.POFile()
po.metadata={'Project-Id-Version':'DDTP local review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2026-12-30 00:00+0000','Last-Translator':'Local review','Language-Team':'Swedish'}
for k in sorted(records):
 r=records[k];short,long=translations[k]
 out.append({'package':k,'description_md5':r['description_md5'],'source_sha256':r['source_sha256'],'release_sha256':r['release_sha256'],'source_short':r['original_short'],'source_long':r['original_long'],'previous_short':r['candidate_short'],'previous_long':r['candidate_long'],'proposed_short':short,'proposed_long':ddtp(long),'status':'local_advisory_only'})
 for source,target in [(r['original_short'].strip(),short),(unwrap(r['original_long']),long)]:
  po.append(polib.POEntry(msgctxt=k+(' short' if source==r['original_short'].strip() else ' long'),msgid=source,msgstr=target))
(root/'proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
po.save(str(root/'delta.po'))
(root/'text.txt').write_text('\n'.join(e.msgstr for e in po))
print('Local proposals',len(out),'QA entries',len(po))
