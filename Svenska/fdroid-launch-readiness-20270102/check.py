import os,subprocess,polib,json
from pathlib import Path
p=Path(__file__).parent
src=os.path.expanduser('~/.cache/fdroid-activation-rebase-20261231/source')
out={}
for section in ['docs','pages','posts']:
 data=subprocess.check_output(['git','-C',src,'show','FETCH_HEAD:po/_'+section+'.pot']).decode()
 pot=polib.pofile(data)
 sv=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101'/('website-'+section+'.sv.po')))
 key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
 a={key(e) for e in pot if not e.obsolete};b={key(e) for e in sv if not e.obsolete}
 out[section]=dict(upstream=len(a),local=len(b),missing=len(a-b),extra=len(b-a))
out['revision']=subprocess.check_output(['git','-C',src,'rev-parse','FETCH_HEAD'],text=True).strip()
(p/'alignment-counts.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
