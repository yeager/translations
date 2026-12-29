"""Run localization checks against the actual combined PR checkout."""
from pathlib import Path
from fluent.syntax import FluentParser,FluentSerializer,ast
import argparse,json,subprocess,tempfile,gzip,polib
p=argparse.ArgumentParser()
p.add_argument('checkout',type=Path)
args=p.parse_args()
root=Path(__file__).resolve().parent
parser=FluentParser()
ser=FluentSerializer()
def entries(path):
    nodes=parser.parse(path.read_text()).body
    assert not any(isinstance(n,ast.Junk) for n in nodes),path
    return {('-' if isinstance(n,ast.Term) else '')+n.id.name:n for n in nodes if isinstance(n,(ast.Message,ast.Term))}
def parts(n):
    if isinstance(n,ast.TextElement):return [n.value]
    if isinstance(n,ast.BaseNode):return [x for k,v in vars(n).items() if k not in ('span','comment') for x in parts(v)]
    if isinstance(n,list):return [x for v in n for x in parts(v)]
    return []
def lint_text(n):
    import re
    n.comment=None
    raw=ser.serialize_entry(n)
    return re.sub(r'(?m)^\s*\.[a-zA-Z0-9-]+ = ?', '',re.sub(r'^-?[a-zA-Z0-9-]+ = ?', '',raw)).strip()
en={};sv={};plain=[];po=polib.POFile()
po.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for slug,path in json.loads((root/'supplements/manifest.json').read_text()).items():
    source=entries(args.checkout/path)
    target=entries(args.checkout/path.replace('/en/','/sv/'))
    expected=entries(root/'original/supplements'/slug/'locales/en/messages.ftl')
    for key in expected:
        assert key in source and key in target,(slug,key)
        a,b=source[key],target[key]
        name=slug+'::'+key
        en[name],sv[name]=lint_text(a),lint_text(b)
        plain.extend(parts(b))
        po.append(polib.POEntry(msgctxt=name,msgid=ser.serialize_entry(a),msgstr=ser.serialize_entry(b)))
out=root/'qa/pr-checks';out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp)
    (t/'en.json').write_text(json.dumps(en,ensure_ascii=False))
    (t/'sv.json').write_text(json.dumps(sv,ensure_ascii=False))
    (t/'sv.txt').write_text('\n'.join(plain))
    po.save(str(t/'sv.po'))
    cmds={
      'lint':['l10n-lint',str(t/'sv.json'),'--reference',str(t/'en.json'),'--language','sv','--terminology','--glossary',str(root/'terminology.tsv'),'--format','json','--output',str(t/'lint.json')],
      'msgfmt':['msgfmt','--check','-o','/dev/null',str(t/'sv.po')],
      'consistency':['svlang','consistency',str(t/'sv.po')],
      'svlang':['svlang','check','--file',str(t/'sv.txt')],
      'hunspell':['hunspell','-d','sv_SE','-l']}
    status={}
    for name,cmd in cmds.items():
        r=subprocess.run(cmd,input=(t/'sv.txt').read_bytes() if name=='hunspell' else None,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        status[name]=r.returncode
        data=(t/'lint.json').read_bytes() if name=='lint' and (t/'lint.json').exists() else r.stdout
        (out/(name+'.gz')).write_bytes(gzip.compress(data.replace(str(t).encode(),b'<temporary>'),mtime=0))
    lint=json.loads((t/'lint.json').read_text())
    summary={'entries':len(en),'exit_codes':status,'lint_errors':lint.get('errors'),'lint_warnings':lint.get('warnings'),'note':'Checks cover the actual combined PR catalog. Spellcheck flags names and technical syntax.'}
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(summary)
