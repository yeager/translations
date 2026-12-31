from pathlib import Path
w=Path(__file__).resolve().parent
p=w/'1';s=(p/'merged').read_text()
s=s.replace('Portuguese, Korean and Hebrew.','Portuguese, Korean, Hebrew and Swedish.').replace('all ten languages','all eleven languages')
(p/'merged').write_text(s)
p=w/'2';s=(p/'merged').read_text()
a=s.index('<<<<<<<');b=s.index('>>>>>>>',a);b=s.index('\n',b)+1
s=s[:a]+"""export const LANGUAGES = ['en', 'zh', 'ja', 'de', 'fr', 'es', 'ru', 'pt', 'ko', 'he', 'sv'];
export const WINDOW_DRAWING_MODES = ['auto', 'gpu', 'cpu'];
export const DEFAULTS = Object.freeze({ port: 0, tray: false, language: 'en', windowDrawing: 'auto' });
"""+s[b:];(p/'merged').write_text(s)
for i in [30,31,36,41,50,55]:
 p=w/str(i);s=(p/'upstream').read_text()
 import re
 def arr(m):
  text=m.group(0)
  return text[:-1]+", 'sv']" if "'he'" in text and "'sv'" not in text else text
 s=re.sub(r"\[(?:'[^'\n]+'(?:,\s*)?)+\]",arr,s)
 if i==30:s=s.replace('assert.equal(langs.length, 10)','assert.equal(langs.length, 11)')
 if i==36:s=s.replace('all ten languages','all eleven languages').replace('assert.equal(langs.length, 10)','assert.equal(langs.length, 11)')
 if i==41:s=s.replace('all nine languages','all supported languages')
 if i in (50,55):s=s.replace('all ten languages','all supported languages').replace('in nine languages','in all supported languages')
 (p/'merged').write_text(s)
