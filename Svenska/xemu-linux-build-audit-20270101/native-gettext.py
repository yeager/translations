import ctypes,locale,os,sys,polib
os.environ['LANGUAGE']='sv'
locale.setlocale(locale.LC_ALL,'sv_SE.UTF-8')
lib=ctypes.CDLL(None)
lib.bindtextdomain.argtypes=[ctypes.c_char_p,ctypes.c_char_p]
lib.bindtextdomain.restype=ctypes.c_char_p
lib.dgettext.argtypes=[ctypes.c_char_p,ctypes.c_char_p]
lib.dgettext.restype=ctypes.c_char_p
assert lib.bindtextdomain(b'xemu',os.fsencode(sys.argv[1]))
entries=[e for e in polib.pofile(sys.argv[2]) if e.translated() and not e.msgctxt and not e.msgid_plural]
for i in range(5):
 for e in entries:
  value=lib.dgettext(b'xemu',e.msgid.encode()).decode()
  assert value==e.msgstr,(e.msgid,value,e.msgstr)
 print('Native gettext round',i+1,len(entries))
