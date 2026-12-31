import os,json,subprocess,tempfile
from pathlib import Path
import polib
here=Path(__file__).resolve().parent
root=Path.home()/'.cache/jasp-native-r-20261231/root'
po=polib.pofile(str(here/'R-added-sv.po'))
def quote(s):return json.dumps(s,ensure_ascii=False)
with tempfile.TemporaryDirectory(prefix='jasp-sv-lookup-') as tmp:
 t=Path(tmp);mo=t/'sv/LC_MESSAGES/R-jaspQualityControl.mo';mo.parent.mkdir(parents=True)
 subprocess.run(['msgfmt','--check','--check-format','-o',str(mo),str(here/'R-added-sv.po')],check=True)
 lines=['args <- commandArgs(trailingOnly=TRUE)',
        'bindtextdomain("R-jaspQualityControl", args[[1]])',
        'domain <- "R-jaspQualityControl"', 'nchecks <- 0L']
 for e in po:
  if not e.msgstr and not e.msgstr_plural: continue
  if e.msgid_plural:
   for n,expected in [(1,e.msgstr_plural[0]),(2,e.msgstr_plural[1]),(0,e.msgstr_plural[1])]:
    lines.append(f'stopifnot(identical(ngettext({n}, {quote(e.msgid)}, {quote(e.msgid_plural)}, domain=domain), {quote(expected)})); nchecks <- nchecks+1L')
  else:
   lines.append(f'stopifnot(identical(gettext({quote(e.msgid)}, domain=domain), {quote(e.msgstr)})); nchecks <- nchecks+1L')
 lines.append('cat("Native R gettext checks:", nchecks, "\n")')
 script=t/'test.R';script.write_text('\n'.join(lines)+'\n')
 env=os.environ.copy()
 env.update(R_HOME=str(root/'usr/lib/R'),R_SHARE_DIR=str(root/'usr/share/R/share'),
            LD_LIBRARY_PATH=str(root/'usr/lib/R/lib'),LC_ALL='sv_SE.UTF-8',LANGUAGE='sv')
 subprocess.run([str(root/'usr/lib/R/bin/exec/R'),'--vanilla','--slave','-f',str(script),'--args',str(t)],env=env,check=True)
