"""Verify every English Fluent message has a Swedish entry in the PR checkout."""
from pathlib import Path
from fluent.syntax import FluentParser,ast
import argparse,subprocess,json,collections,copy
p=argparse.ArgumentParser()
p.add_argument('checkout',type=Path)
args=p.parse_args()
root=args.checkout.resolve()
parser=FluentParser()
def entries(path):
    if not path.exists():return {}
    nodes=parser.parse(path.read_text()).body
    assert not any(isinstance(n,ast.Junk) for n in nodes),path
    return {('-' if isinstance(n,ast.Term) else '')+n.id.name:n for n in nodes if isinstance(n,(ast.Message,ast.Term))}
def references(n):
    c=collections.Counter()
    def walk(x):
        if isinstance(x,ast.SelectExpression):
            exact=next((v for v in x.variants if isinstance(v.key,ast.NumberLiteral) and v.key.value=='1'),None)
            one=next((v for v in x.variants if isinstance(v.key,ast.Identifier) and v.key.name=='one'),None)
            if exact and one and exact.value.equals(one.value):x.variants.remove(one)
        if isinstance(x,ast.VariableReference):c['$'+x.id.name]+=1
        if isinstance(x,ast.TermReference):c['-'+x.id.name]+=1
        if isinstance(x,ast.BaseNode):
            for k,v in vars(x).items():
                if k not in ('span','comment'):walk(v)
        elif isinstance(x,list):
            for v in x:walk(v)
    walk(n)
    return c
files=subprocess.check_output(['git','-C',str(root),'ls-files','-z','*.ftl']).decode().split('\0')
files=[f for f in files if '/locales/en/' in f]
missing=[];mismatches=[];count=0
for f in files:
    en=entries(root/f);sv=entries(root/f.replace('/locales/en/','/locales/sv/'))
    count+=len(en)
    for k,n in en.items():
        if k not in sv:missing.append([f,k]);continue
        target=copy.deepcopy(sv[k])
        if k=='rover-vault-idle-after':
            # Swedish adds a singular category absent from the English selector.
            select=target.value.elements[0].expression
            one=next(v for v in select.variants if isinstance(v.key,ast.Identifier) and v.key.name=='one')
            other=next(v for v in select.variants if isinstance(v.key,ast.Identifier) and v.key.name=='other')
            assert references(one.value)==references(other.value)
            select.variants.remove(one)
        if references(n)!=references(target) or [a.id.name for a in n.attributes]!=[a.id.name for a in sv[k].attributes]:
            mismatches.append([f,k])
result={'english_files':len(files),'english_messages':count,'missing':missing,'reference_or_attribute_mismatches':mismatches}
out=Path(__file__).resolve().parent/'qa/pr-checks/coverage.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
assert not missing and not mismatches
