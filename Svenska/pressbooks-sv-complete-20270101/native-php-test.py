import os,subprocess,tempfile,json,polib
from pathlib import Path
root=Path.home()/'.cache/pressbooks-php-runtime/root'
php=root/'usr/bin/php8.5'
extension=next((root/'usr/lib/php').glob('*/gettext.so'))
p=polib.pofile('pressbooks-sv_SE.po')
fixtures=[{'source':e.msgid,'plural':e.msgid_plural,'context':e.msgctxt,'target':e.msgstr,'forms':e.msgstr_plural} for e in p]
with tempfile.TemporaryDirectory() as d:
 t=Path(d);mo=t/'sv/LC_MESSAGES/pressbooks.mo';mo.parent.mkdir(parents=True)
 subprocess.run(['msgfmt','--check','--check-format','-o',str(mo),'pressbooks-sv_SE.po'],check=True,capture_output=True)
 (t/'fixtures.json').write_text(json.dumps(fixtures,ensure_ascii=False))
 env=os.environ.copy();env.update(LANGUAGE='sv',LC_ALL='sv_SE.UTF-8')
 result=subprocess.run([str(php),'-n','-d','extension='+str(extension),str(Path('native-php-test.php').resolve()),str(t)],env=env,check=True,text=True,capture_output=True)
 print(result.stdout,end='')
