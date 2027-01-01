import os,subprocess,tempfile
from pathlib import Path
import polib
here=Path(__file__).resolve().parent
root=Path.home()/'.cache/jasp-native-r-20261231/root'
p=polib.pofile(str(here/'catalog.po'))
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp); mo=t/'sv/LC_MESSAGES/R-jaspDesktop.mo'; mo.parent.mkdir(parents=True)
 subprocess.run(['msgfmt','--check','--check-format','-o',str(mo),str(here/'catalog.po')],check=True)
 script=t/'test.R'
 script.write_text('''args <- commandArgs(trailingOnly=TRUE)
bindtextdomain("R-jaspDesktop", args[[1]])
d <- "R-jaspDesktop"
a <- gettextf("The extra options given to %s must be named, each name once.", "Analys", domain=d)
b <- gettextf("%1$s has no option %2$s. Options of an older version need the `version` they were written for.", "Analys", "mått", domain=d)
stopifnot(identical(a, "De extra alternativen till Analys måste ha namn, och varje namn får bara förekomma en gång."))
stopifnot(identical(b, "Analys har inget alternativ som heter mått. För alternativ från en äldre version måste du ange den `version` som de skrevs för."))
cat("2 native R gettextf checks passed\\n")
''')
 env=os.environ.copy()
 env.update(R_HOME=str(root/'usr/lib/R'),R_SHARE_DIR=str(root/'usr/share/R/share'),LD_LIBRARY_PATH=str(root/'usr/lib/R/lib'),LC_ALL='sv_SE.UTF-8',LANGUAGE='sv')
 subprocess.run([str(root/'usr/lib/R/bin/exec/R'),'--vanilla','--slave','-f',str(script),'--args',str(t)],env=env,check=True)
