from pathlib import Path
import subprocess,json,polib,collections,re
for n,expected in [(372,1340),(374,1440)]:
 for kind in ['build','qa','merge']:
  src=Path(f'{kind}_helixscreen_370.py').read_text()
  assert '370' in src
  Path(f'{kind}_helixscreen_{n}.py').write_text(src.replace('370',str(n)))
 for kind in ['build','qa']:
  subprocess.run(['python3',f'{kind}_helixscreen_{n}.py'],check=True)
 po=f'helixscreen-reviewed-{n}.po'
 assert len(polib.pofile(po))==expected
 with open(f'helixscreen-{n}-lint.json','w') as f:
  r=subprocess.run(['l10n-lint','--format','json',po],stdout=f)
 assert json.load(open(f'helixscreen-{n}-lint.json'))['errors']==0
 with open(f'helixscreen-{n}-msgfmt.txt','w') as f:
  subprocess.run(['msgfmt','--check','-o','/dev/null',po],stderr=f,check=True)
 subprocess.run(['python3',f'merge_helixscreen_{n}.py'],check=True)
 pat=re.compile(r"%(?:\d+\$)?[-+#0 ']*\d*(?:\.\d+)?(?:hh|h|ll|l|z|t|j)?[diuoxXfFeEgGaAcsp%]")
 assert not [(e.msgctxt,pat.findall(e.msgid),pat.findall(e.msgstr)) for e in polib.pofile(po) if collections.Counter(pat.findall(e.msgid))!=collections.Counter(pat.findall(e.msgstr))]
 print('verified round',n,expected,flush=True)
