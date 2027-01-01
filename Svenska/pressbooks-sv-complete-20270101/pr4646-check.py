import os,subprocess,tempfile
from pathlib import Path
import polib
root=Path.home()/'.cache/pressbooks-php-runtime/root'
php=root/'usr/bin/php8.5'
extension=next((root/'usr/lib/php').glob('*/gettext.so'))
p=polib.pofile('pr4646-additions.po')
Path('pr4646-text.txt').write_text('\n'.join(e.msgstr or '\n'.join(e.msgstr_plural.values()) for e in p)+'\n')
with tempfile.TemporaryDirectory() as d:
 t=Path(d);mo=t/'sv/LC_MESSAGES/pressbooks.mo';mo.parent.mkdir(parents=True)
 subprocess.run(['msgfmt','--check','--check-format','-o',str(mo),'pr4646-additions.po'],check=True,capture_output=True)
 script=t/'test.php'
 script.write_text("""<?php
setlocale(LC_ALL, 'sv_SE.UTF-8') ?: throw new Exception('Locale');
bindtextdomain('pressbooks', $argv[1]);
if (dgettext('pressbooks', 'UPPERCASE') !== 'VERSALER') throw new Exception('Uppercase');
if (dgettext('pressbooks', 'unlock your theme') !== 'lås upp ditt tema') throw new Exception('Unlock');
foreach ([1, 2] as $n) {
 $s = sprintf(dngettext('pressbooks', '%d export job queued.', '%d export jobs queued.', $n), $n);
 if ($s !== "$n exportjobb har lagts i kön.") throw new Exception('Plural');
}
echo "4 PR-specific PHP checks passed\\n";
""")
 env=os.environ.copy();env.update(LANGUAGE='sv',LC_ALL='sv_SE.UTF-8')
 subprocess.run([str(php),'-n','-d','extension='+str(extension),str(script),str(t)],env=env,check=True)
