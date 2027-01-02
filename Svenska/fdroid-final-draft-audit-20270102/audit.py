from pathlib import Path
import collections,json,re,polib
root=Path(__file__).resolve().parent
draft=root/'website-posts.sv.po'
po=polib.pofile(str(draft))
patterns={
 'markdown_destinations':r'\]\(([^\n]*?)\)',
 'html_href':r'\bhref="([^"]+)"',
 'html_src':r'\bsrc="([^"]+)"',
 'liquid_assets_and_posts':r'{%\s*(?:asset|post_url)\s+.*?%}',
 'bold_markers':r'\*\*',
 'liquid_variables':r'{{\s*[^}]+}}',
 'inline_code':r'`[^`\n]+`',
}
report={'entries':len(po),'obsolete':sum(e.obsolete for e in po),'fuzzy':sum(e.fuzzy and not e.obsolete for e in po),'empty':sum(not e.obsolete and not e.msgstr and not e.msgstr_plural for e in po),'checks':{}}
for name,pat in patterns.items():
 differences=[]
 for i,e in enumerate(po):
  a,b=(collections.Counter(re.findall(pat,s)) for s in (e.msgid,e.msgstr))
  if a!=b: differences.append({'index':i,'source_only':list((a-b).elements()),'target_only':list((b-a).elements())})
 report['checks'][name]=differences
(root/'audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='checks'}))
print({k:len(v) for k,v in report['checks'].items()})
