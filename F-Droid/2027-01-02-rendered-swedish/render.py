from pathlib import Path
import subprocess,os,shutil
root=Path(__file__).resolve().parent
src=Path('/tmp/fdroid-website-source-check-20270102')
ex=Path('/tmp/fdroid-extracted-pot-20270102')
tools=Path('/tmp/fdroid-po4a-tools-20270102/root')
env=os.environ.copy()
env['PERL5LIB']=str(tools/'usr/share/perl5')+':'+str(tools/'usr/lib/x86_64-linux-gnu/perl5/5.42')
for section in ['docs','pages','posts']:
 out=root/'rendered'/('_'+section)/'sv'
 out.mkdir(parents=True,exist_ok=True)
 po=root/(section+'.sv.po')
 source=(root.parent/'fdroid-website-source-check-20270102/docs.source-aligned.sv.po' if section=='docs' else root.parent/('fdroid-weblate-po-upload-20270101/website-'+section+'.sv.po'))
 shutil.copyfile(source,po)
 conf=f"""[po4a_langs] sv
[po4a_paths] {ex}/_{section}.pot sv:{po}
[options] opt:"--addendum-charset=UTF-8" opt:"--localized-charset=UTF-8" opt:"--master-charset=UTF-8" opt:"--master-language=en_US" opt:"--msgmerge-opt='--no-wrap'" opt:"--porefs=file" opt:"--wrap-po=newlines"
[po4a_alias:markdown] text opt:"--option markdown" opt:"--option yfm_keys=title" opt:"--addendum-charset=UTF-8" opt:"--localized-charset=UTF-8" opt:"--master-charset=UTF-8" opt:"--keep=80"
"""
 files=[]
 for f in sorted((src/('_'+section)).glob('*.md')):
  if section=='posts' and f.name.startswith('202') and ('twif' in f.name or f.name.startswith(tuple(str(y)+'-this-week-in-' for y in range(2020,2030)))):continue
  files.append(f);conf+=f'[type: markdown] {f} sv:{out}/{f.name}\n'
 cfg=root/(section+'.conf');cfg.write_text(conf)
 r=subprocess.run([str(tools/'usr/bin/po4a'),'--no-update','--force','--no-backups','--quiet',str(cfg)],env=env,capture_output=True,text=True)
 (root/(section+'.log')).write_text(r.stdout+r.stderr)
 if r.returncode:raise SystemExit(section+': '+r.stderr[-1000:])
 rendered=list(out.glob('*.md'))
 print(section,'source',len(files),'rendered',len(rendered))
