from pathlib import Path
import polib,re,json,os,subprocess,tempfile
r=Path(__file__).resolve().parent
p=polib.pofile(str(r/'R-added-sv.po'))
pat=re.compile(r'%(?:(\d+)\$)?[-+#0]*(?:\d+)?(?:\.\d+)?([sdifgexXoc%])')
def quote(s):return json.dumps(s,ensure_ascii=False)
lines=['n <- 0L']
for e in p:
 pairs=[(e.msgid,e.msgstr)] if not e.msgid_plural else [(e.msgid,e.msgstr_plural[0]),(e.msgid_plural,e.msgstr_plural[1])]
 for source,target in pairs:
  matches=[m for m in pat.finditer(source) if m[2]!='%']
  if not matches:continue
  types={};seq=0
  for m in matches:
   if m[1]:i=int(m[1])
   else:seq+=1;i=seq
   types[i]=m[2]
  args=['1L' if types.get(i) in ('d','i','o','x','X') else '1.25' if types.get(i) in ('f','g','e') else '"x"' for i in range(1,max(types)+1)]
  lines.append('invisible(do.call(sprintf, list('+quote(source)+', '+', '.join(args)+')))')
  lines.append('invisible(do.call(sprintf, list('+quote(target)+', '+', '.join(args)+'))); n <- n+1L')
lines.append('cat("Native printf cases:", n, "\\n")')
root=Path.home()/'.cache/jasp-native-r-20261231/root'
env={**os.environ,'R_HOME':str(root/'usr/lib/R'),'R_SHARE_DIR':str(root/'usr/share/R/share'),'LD_LIBRARY_PATH':str(root/'usr/lib/R/lib'),'LC_ALL':'sv_SE.UTF-8'}
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'test.R';f.write_text('\n'.join(lines)+'\n')
 subprocess.run([str(root/'usr/lib/R/bin/exec/R'),'--vanilla','--slave','-f',str(f)],check=True,env=env)
