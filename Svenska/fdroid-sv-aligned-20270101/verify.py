from pathlib import Path
import polib,subprocess,json
root=Path(__file__).resolve().parent
repo=Path.home()/'.cache/fdroid-activation-rebase-20261231/source'
key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
out={}
for n in ['docs','pages','posts']:
 t=polib.pofile(subprocess.check_output(['git','-C',str(repo),'show',f'origin/master:po/_{n}.pot'],text=True))
 p=polib.pofile(str(root/f'website-{n}.sv.po'))
 assert {key(e) for e in t}=={key(e) for e in p}
 assert not any(e.obsolete or 'fuzzy' in e.flags or not (e.msgstr or e.msgstr_plural and all(e.msgstr_plural.values())) for e in p)
 subprocess.run(['msgfmt','--check','--check-format',str(root/f'website-{n}.sv.po'),'-o','/dev/null'],check=True,capture_output=True)
 out[n]=len(p)
print(json.dumps(out))
