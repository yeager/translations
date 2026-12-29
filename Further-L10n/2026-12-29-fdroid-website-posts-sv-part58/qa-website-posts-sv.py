import polib,re,collections,json
from pathlib import Path
src=polib.pofile('website-posts-en.po'); dst=polib.pofile('website-posts-sv.po')
patterns={
 'urls':r'https?://[^\s<>)\]"\x60]+',
 'liquid':r'{[{%][\s\S]*?[%}]}',
 'inline_code':r'\x60[^\x60]+\x60',
 'html_links':r'href="([^"]+)"',
}
issues=[]
for i,(a,b) in enumerate(zip(src,dst)):
 assert a.msgid==b.msgid and a.msgctxt==b.msgctxt
 if not b.msgstr: continue
 for label,pat in patterns.items():
  x=collections.Counter(re.findall(pat,a.msgid));y=collections.Counter(re.findall(pat,b.msgstr))
  if x!=y:issues.append({'index':i,'check':label,'source_only':list((x-y).elements()),'translation_only':list((y-x).elements())})
report={'total':len(dst),'translated':len(dst.translated_entries()),'fuzzy':len(dst.fuzzy_entries()),'format_differences':issues}
Path('website-posts-sv-checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(report,ensure_ascii=False)[:2500])
