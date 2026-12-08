import os,subprocess,sys
from pathlib import Path
repo=Path('translations').resolve()
snapshot=repo/'Transifex/2026-12-08'
exclude={'backup-work','tm-work','.git'}
index=repo/'.git'/'index-transifex-snapshot-20261208'
if index.exists(): raise SystemExit(f'isolated index already exists: {index}')
def run(args,env=None,capture=True):
 return subprocess.run(['git','-C',str(repo),*args],check=True,text=True,capture_output=capture,env=env)
# Refresh only the remote-tracking ref. No branch or working-tree changes.
run(['fetch','origin','main'])
parent=run(['rev-parse','origin/main']).stdout.strip()
env=os.environ.copy();env['GIT_INDEX_FILE']=str(index)
try:
 run(['read-tree',parent],env=env)
 files=sorted(p for p in snapshot.rglob('*') if p.is_file() and not any(part in exclude for part in p.relative_to(snapshot).parts))
 if not files:raise SystemExit('no snapshot files found')
 snapshot_rel=snapshot.relative_to(repo).as_posix()
 local_paths={p.relative_to(repo).as_posix() for p in files}
 tracked=run(['ls-files','--',snapshot_rel],env=env).stdout.splitlines()
 stale=[name for name in tracked if name not in local_paths and not any(part in exclude for part in Path(name).relative_to(snapshot_rel).parts)]
 for name in stale:run(['update-index','--force-remove','--',name],env=env)
 for path in files:
  blob=run(['hash-object','-w','--',str(path)]).stdout.strip()
  rel=path.relative_to(repo).as_posix()
  run(['update-index','--add','--cacheinfo',f'100644,{blob},{rel}'],env=env)
 tree=run(['write-tree'],env=env).stdout.strip()
 commit=run(['commit-tree',tree,'-p',parent,'-m','Back up Transifex reviews from 2026-12-08']).stdout.strip()
 # Push the single fast-forward commit directly to main; no branch is created.
 run(['push','origin',f'{commit}:refs/heads/main'],capture=False)
 latest=run(['ls-remote','origin','refs/heads/main']).stdout.split()[0]
 if latest!=commit:raise SystemExit(f'push readback mismatch: expected {commit}, got {latest}')
 print(f'committed {len(files)} files; removed {len(stale)} stale files; {sum(p.stat().st_size for p in files)} bytes; main={commit}')
finally:
 if index.exists():index.unlink()
