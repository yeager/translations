import importlib.util,sys,pathlib,tempfile,collections,re,polib
root=pathlib.Path(__file__).resolve().parent
source=pathlib.Path(sys.argv[1])/'tuxemon/locale'
def load(name):
 spec=importlib.util.spec_from_file_location(name,source/(name+'.py'))
 mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod;spec.loader.exec_module(mod);return mod
compiler=load('compiler');translator=load('translator')
p=polib.pofile(str(root/'weblate-sv.po'))
s=(root/'live-source-en.po').read_text()
s=re.sub(r'^#(?=[A-Za-z])','# ',s,flags=re.M)
s=re.sub(r'^((?:msgid|msgstr(?:\[\d+\])?|msgctxt)\s+"(?:[^"\\]|\\.)*")\s+#.*$',r'\1',s,flags=re.M)
en={e.msgid:e.msgstr for e in polib.pofile(s) if e.msgid}
assert set(en)=={e.msgid for e in p}
pat=r'\$?\{\{?[A-Za-z_][\w.]*\}\}?'
for e in p:
 if e.msgstr:assert collections.Counter(re.findall(pat,en[e.msgid]))==collections.Counter(re.findall(pat,e.msgstr)),e.msgid
with tempfile.TemporaryDirectory() as tmp:
 c=compiler.GettextCompiler(pathlib.Path(tmp))
 c.compile_gettext(root/'weblate-sv.po',c.get_mo_path('sv','LC_MESSAGES','base'))
 t=translator.TranslatorPo('sv','base',pathlib.Path(tmp)/'l18n')
 for e in p:
  if e.msgstr:assert t.translate(e.msgid)==e.msgstr,e.msgid
print('Verified',len(p),'keys,',sum(bool(e.msgstr) for e in p),'translations and placeholders using Tuxemon compiler and translator')
