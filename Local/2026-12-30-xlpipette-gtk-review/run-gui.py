import os,sys,subprocess,pathlib
t=pathlib.Path(sys.argv[1]);r,w=os.pipe()
env=os.environ|{'LD_LIBRARY_PATH':str(t/'root/usr/lib/x86_64-linux-gnu')}
with (t/'xvfb.log').open('w') as log:
 p=subprocess.Popen([str(t/'root/usr/bin/Xvfb'),'-displayfd',str(w),'-screen','0','1280x900x24','-nolisten','tcp','-ac'],pass_fds=(w,),stdout=log,stderr=log,env=env)
 os.close(w)
 try:
  with os.fdopen(r) as f: display=f.readline().strip()
  if not display:raise RuntimeError('Xvfb failed to start')
  env=os.environ|{'DISPLAY':':'+display,'GDK_BACKEND':'x11','LANG':'sv_SE.UTF-8','LC_ALL':'sv_SE.UTF-8','LANGUAGE':'sv','HOME':str(t/'home'),'XDG_CONFIG_HOME':str(t/'home/config'),'XDG_CACHE_HOME':str(t/'home/cache')}
  result=subprocess.run(['/usr/bin/python3',str(t/'gui-check.py'),str(t/'app-usr-parent')],env=env,timeout=30)
  sys.exit(result.returncode)
 finally:
  p.terminate();p.wait(timeout=5)
