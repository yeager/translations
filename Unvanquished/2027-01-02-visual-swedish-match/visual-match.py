from pathlib import Path
import subprocess,os,time,tempfile,shutil,json
root=Path(__file__).resolve().parent
xdotool='/tmp/unv-xdotool-20270102/root/usr/bin/xdotool'
envlib='/tmp/unv-xdotool-20270102/root/usr/lib/x86_64-linux-gnu'
base=Path.home()/'.local/share/unvanquished/base'
temp=Path(tempfile.mkdtemp(prefix='unv-sv-visual-'))
auth=temp/'Xauthority';display=':96'
if Path('/tmp/.X11-unix/X96').exists():raise SystemExit('Display :96 already in use')
cookie=subprocess.check_output(['mcookie']).decode().strip()
subprocess.run(['xauth','-f',str(auth),'add',display,'.',cookie],check=True)
env=os.environ.copy()
env.pop('WAYLAND_DISPLAY',None)
env.pop('WAYLAND_SOCKET',None)
env.update(DISPLAY=display,XAUTHORITY=str(auth),LIBGL_ALWAYS_SOFTWARE='1',SDL_AUDIODRIVER='dummy',SDL_VIDEODRIVER='x11',XDG_SESSION_TYPE='x11')
xvfb='/tmp/unv-xvfb-20270102/root/usr/bin/Xvfb'
ffmpeg=str(Path.home()/'.local/bin/ffmpeg')
x=game=None
try:
 with (root/'match-xvfb.log').open('w') as xl,(root/'match-game-test.log').open('w') as gl:
  x=subprocess.Popen([xvfb,display,'-screen','0','1280x800x24','-nolisten','tcp','-auth',str(auth)],env=env,stdout=xl,stderr=subprocess.STDOUT)
  for _ in range(50):
   if Path('/tmp/.X11-unix/X96').exists():break
   if x.poll() is not None:raise RuntimeError('Xvfb exited')
   time.sleep(.1)
  home=temp/'home';home.mkdir()
  game=subprocess.Popen([str(base/'daemon'),'-noforward','-homepath',str(home),'-libpath',str(base),'-pakpath',str(base/'pkg'),'-set','language','sv','-set','r_fullscreen','0','+map','yocto'],env=env,stdout=gl,stderr=subprocess.STDOUT)
  time.sleep(30)
  if game.poll() is None:
   ui_env=env.copy();ui_env['LD_LIBRARY_PATH']=envlib
   subprocess.run([xdotool,'key','Escape'],env=ui_env,check=True)
   time.sleep(5)
  result={'game_running_at_capture':game.poll() is None,'xvfb_running_at_capture':x.poll() is None}
  if result['game_running_at_capture']:
   r=subprocess.run([ffmpeg,'-hide_banner','-loglevel','error','-f','x11grab','-video_size','1280x800','-i',display+'.0','-frames:v','1','-y',str(root/'match-menu-test.png')],env=env,capture_output=True,text=True,timeout=20)
   result['capture_exit']=r.returncode
  (root/'match-visual-result.json').write_text(json.dumps(result,indent=2)+'\n')
finally:
 for proc in (game,x):
  if proc and proc.poll() is None:
   proc.terminate()
   try:proc.wait(timeout=5)
   except subprocess.TimeoutExpired:proc.kill();proc.wait()
 shutil.rmtree(temp)
