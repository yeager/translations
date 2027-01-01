import json,subprocess,tempfile
from pathlib import Path
import polib
home=Path.home()/'.cache'
php=home/'pressbooks-php-runtime/root/usr/bin/php8.5'
wp=home/'pressbooks-wp-runtime'
p=polib.pofile('pressbooks-sv_SE.po')
fixtures=[{'source':e.msgid,'plural':e.msgid_plural,'context':e.msgctxt,'target':e.msgstr,'forms':e.msgstr_plural} for e in p]
with tempfile.TemporaryDirectory() as d:
 t=Path(d);mo=t/'pressbooks.mo';data=t/'fixtures.json'
 subprocess.run(['msgfmt','--check','--check-format','-o',str(mo),'pressbooks-sv_SE.po'],check=True,capture_output=True)
 data.write_text(json.dumps(fixtures,ensure_ascii=False))
 subprocess.run([str(php),'-n',str(Path('wordpress-test.php').resolve()),str(wp),str(mo),str(data)],check=True)
