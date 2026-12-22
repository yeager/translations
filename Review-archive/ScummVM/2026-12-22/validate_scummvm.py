import json,re
from pathlib import Path
import polib
base=Path('translations-backup/ScummVM/2026-12-22')
PH=re.compile(r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?(?:hh|h|ll|l|z|j|t|L)?[diuoxXfFeEgGaAcspn%]')
URL=re.compile(r"""https?://[^\s)\]>"]+|(?<!\()/(?:downloads|data|frs|poll|documentation)[^\s)\]>"]*""")
LINK=re.compile(r'(?<!!)\[([^\]]*)\]\(([^)]*)\)')
TAG=re.compile(r'</?[A-Za-z][^>]*>')
MARK=re.compile(r'(?<!\\)(?:\*\*.*?\*\*|__.*?__|~~.*?~~|`[^`]*`)')
ITALIC_STAR=re.compile(r'(?<![\\*])\*(?!\*)[^*\n]+\*(?!\*)')
ITALIC_UNDER=re.compile(r'(?<![\\_])_(?!_)\w[^_\n]*?\w_(?!_)')
ACCEL=re.compile(r'~[^~]+~')
IMAGE=re.compile(r'!\[[^\]]*\]\(([^)]*)\)')
reports=[]
def check(label, src, tgt):
 problems=[]
 a=[x for x in PH.findall(src) if x!='%%']; b=[x for x in PH.findall(tgt) if x!='%%']
 if sorted(a)!=sorted(b): problems.append(('placeholder',a,b))
 if len(re.findall(r'%%',src))!=len(re.findall(r'%%',tgt)): problems.append(('escaped-percent',len(re.findall(r'%%',src)),len(re.findall(r'%%',tgt))))
 if len(re.findall(r'\n',src))!=len(re.findall(r'\n',tgt)): problems.append(('newline-count',src.count('\n'),tgt.count('\n')))
 su=[x for x in URL.findall(src)]; tu=[x for x in URL.findall(tgt)]
 if su!=tu: problems.append(('URLs',su,tu))
 sh=[x[1] for x in LINK.findall(src)]; th=[x[1] for x in LINK.findall(tgt)]
 if sh!=th: problems.append(('markdown-hrefs',sh,th))
 if TAG.findall(src)!=TAG.findall(tgt): problems.append(('markup-tags',TAG.findall(src),TAG.findall(tgt)))
 def markup_counts(value):
  value=re.sub(r'!?\[[^]]*\]\([^)]*\)', '[LINK](URL)', value)
  return (len(re.findall(r'(?<!\\)\*\*.*?\*\*',value,re.S)), len(ITALIC_STAR.findall(value))+len(ITALIC_UNDER.findall(value)), len(re.findall(r'(?<!\\)~~.*?~~',value,re.S)), len(re.findall(r'`[^`]*`',value)))
 if markup_counts(src)!=markup_counts(tgt): problems.append(('markdown-markup-count',markup_counts(src),markup_counts(tgt)))
 if ACCEL.findall(src)!=ACCEL.findall(tgt): problems.append(('accelerators',ACCEL.findall(src),ACCEL.findall(tgt)))
 if IMAGE.findall(src)!=IMAGE.findall(tgt): problems.append(('image-hrefs',IMAGE.findall(src),IMAGE.findall(tgt)))
 if problems: reports.append((label,problems))
for basepath,sourcefile,deltafile in [
 (base/'scummvm','scummvm-en-source.po','scummvm-reviewed-delta.po'),
 (base/'scummvm-website','news-en-source.po','news-sv-reviewed-delta.po')]:
 src=polib.pofile(str(basepath/sourcefile)); delta=polib.pofile(str(basepath/deltafile))
 lookup={(e.msgctxt,e.msgid):e for e in src}
 for e in delta:
  se=lookup.get((e.msgctxt,e.msgid))
  if se is None:
   matches=[x for x in src if x.msgid==e.msgid]
   if len(matches)==1: se=matches[0]
   else: reports.append((f'{deltafile}:{e.msgid[:60]}',[('source-entry-ambiguity',len(matches))])); continue
  check(f'{deltafile}:{e.msgctxt or e.msgid[:65]}',se.msgid,e.msgstr)
print('custom preservation findings:',len(reports))
for row in reports[:40]: print(row)
(base/'validation-custom.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2)+'\n')
