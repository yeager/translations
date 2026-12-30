import os,sys,pexpect,locale,json,time
from pathlib import Path
r=Path(sys.argv[1])
env=dict(os.environ,LANG='sv_SE.UTF-8',LC_ALL='sv_SE.UTF-8',LANGUAGE='sv',TERM='xterm-256color',HOME=str(r/'local'))
locale.setlocale(locale.LC_ALL,'sv_SE.UTF-8')
import ctypes
lib=ctypes.CDLL(None)
lib.nl_langinfo.argtypes=[ctypes.c_int];lib.nl_langinfo.restype=ctypes.c_char_p
import locale as l
yes=lib.nl_langinfo(l.YESEXPR).decode();no=lib.nl_langinfo(l.NOEXPR).decode()
p=pexpect.spawn(str(r/'mutt'),['-n','-F','/dev/null','-e','set quit=ask-yes','-f',str(r/'test-mailbox')],env=env,encoding='utf-8',timeout=12,dimensions=(35,120))
try:
 time.sleep(0.3)
 assert p.isalive()
 p.send('q');p.expect('Avsluta Mutt\\?')
 p.expect('ja');p.expect('nej')
 p.send('n')
 time.sleep(0.3)
 assert p.isalive()
 p.send('q');p.expect('Avsluta Mutt\\?');p.send('j');p.expect(pexpect.EOF)
 p.close()
 assert p.exitstatus==0,p.exitstatus
 print(json.dumps({'swedish_prompt':True,'no_key_kept_open':True,'yes_key_exited':True,'exit_status':p.exitstatus,'yes_expression':yes,'no_expression':no},ensure_ascii=False,indent=2))
finally:
 if p.isalive():p.close(force=True)
