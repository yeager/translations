"""Materialize the pinned locale patch in an isolated Git index."""
import os,pathlib,subprocess,sys
repo=pathlib.Path(sys.argv[1]); dest=pathlib.Path(sys.argv[2]).resolve()
dest.mkdir(parents=True,exist_ok=True)
base='6473705a4a38d82a216b20874826ab489aa78990'
env=os.environ|{'GIT_INDEX_FILE':str(dest/'index')}
def git(*args):
 return subprocess.check_output(['git','-C',str(repo),*args],env=env)
git('read-tree',base)
git('apply','--cached',str(pathlib.Path(__file__).with_name('swedish-localization.patch').resolve()))
files=git('ls-tree','-r','--name-only',base,'--','config/locales').decode().splitlines()
loc=dest/'config/locales';loc.mkdir(parents=True,exist_ok=True)
for f in files:
 if f.endswith('.en.yml') or f=='config/locales/en.yml':
  (loc/pathlib.Path(f).name).write_bytes(git('show',':'+f))
for f in git('diff','--cached','--name-only',base).decode().splitlines():
 if f.startswith('config/locales/') and (f.endswith('.sv.yml') or f=='config/locales/sv.yml'):
  (loc/pathlib.Path(f).name).write_bytes(git('show',':'+f))
print('Materialized',len(list(loc.glob('*.sv.yml')))+1,'Swedish catalogs')
