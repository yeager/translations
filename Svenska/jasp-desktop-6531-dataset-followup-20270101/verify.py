from pathlib import Path
import json,os,subprocess,tempfile,polib
here=Path(__file__).resolve().parent
root=Path.home()/'.cache/jasp-native-r-20261231/root'
p=polib.pofile(str(here/'catalog.po'))
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp)
 path=t/'QMLComponents/rsyntax/rsyntax.cpp';path.parent.mkdir(parents=True)
 path.write_bytes((here/'source.cpp').read_bytes())
 subprocess.run(['git','apply','--check',str(here/'proposed.patch')],cwd=t,check=True)
 subprocess.run(['git','apply',str(here/'proposed.patch')],cwd=t,check=True)
 assert path.read_bytes()==(here/'source-proposed.cpp').read_bytes()
 line=next(l for l in path.read_text().splitlines() if 'stop(gettextf(' in l and 'must be a named list keyed by dataset title' in l)
 emitted=json.loads('"'+line.split('+ "',1)[1])
 assert emitted==(here/'emitted.R').read_text()
 mo=t/'sv/LC_MESSAGES/R-jaspDesktop.mo';mo.parent.mkdir(parents=True)
 subprocess.run(['msgfmt','--check','--check-format','-o',str(mo),str(here/'catalog.po')],check=True)
 script=t/'test.R'
 script.write_text('''args <- commandArgs(trailingOnly=TRUE)
bindtextdomain("R-jaspDesktop", args[[1]])
gettextf <- function(fmt, ...) base::gettextf(fmt, ..., domain="R-jaspDesktop")
expr <- parse(file=args[[2]])
for (opts in list(c("primary"), c("mått%", "secondary"))) {
 selectionOptions <- opts
 datasets <- list(Iris=1, Sömn=2)
 actual <- tryCatch(eval(expr), error=conditionMessage)
 expected <- paste0("`datasets` måste vara en namngiven lista med datamängdernas titlar som nycklar (t.ex. list(Iris = iris)). Alternativen ", paste(opts, collapse=", "), " väljer ingen av titlarna: ", paste(names(datasets), collapse=", "))
 stopifnot(identical(actual, expected))
}
cat("2 native R diagnostic checks passed\\n")
''')
 env=os.environ.copy()
 env.update(R_HOME=str(root/'usr/lib/R'),R_SHARE_DIR=str(root/'usr/share/R/share'),LD_LIBRARY_PATH=str(root/'usr/lib/R/lib'),LC_ALL='sv_SE.UTF-8',LANGUAGE='sv')
 subprocess.run([str(root/'usr/lib/R/bin/exec/R'),'--vanilla','--slave','-f',str(script),'--args',str(t),str(here/'emitted.R')],env=env,check=True)
