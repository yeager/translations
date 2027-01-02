from pathlib import Path
src=Path('/tmp/fdroid-website-source-check-20270102')
out=Path('/tmp/fdroid-extracted-pot-20270102');out.mkdir(exist_ok=True)
for section in ['_docs','_pages','_posts']:
 files=[]
 for f in sorted((src/section).glob('*.md')):
  if section=='_posts' and f.name.startswith('202') and ('twif' in f.name or f.name.startswith(tuple(str(y)+'-this-week-in-' for y in range(2020,2030)))):continue
  files.append(f)
 conf=f"""[po4a_langs] sv
[po4a_paths] {out}/{section}.pot $lang:{out}/{section}.$lang.po
[options] opt:"--addendum-charset=UTF-8" opt:"--localized-charset=UTF-8" opt:"--master-charset=UTF-8" opt:"--master-language=en_US" opt:"--msgmerge-opt='--no-wrap'" opt:"--porefs=file" opt:"--wrap-po=newlines"
[po4a_alias:markdown] text opt:"--option markdown" opt:"--option yfm_keys=title" opt:"--addendum-charset=UTF-8" opt:"--localized-charset=UTF-8" opt:"--master-charset=UTF-8" opt:"--keep=80"
"""
 for f in files:conf+=f'[type: markdown] {f} $lang:{out}/$lang/{f.name}\n'
 (out/(section+'.conf')).write_text(conf)
 print(section,len(files))
