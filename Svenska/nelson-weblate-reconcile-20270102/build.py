from pathlib import Path
import collections,json,sys,polib,re
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download
def read(f):return json.loads(f.read_text())
def write(f,d):f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
web=p.parent/'nelson-sv-web-20261231'
source=read(web/'source.json')
assert json.loads(download('nelson','translations','en'))==source, 'Weblate source changed'
base=read(p.parent/'nelson-weblate-aligned-20270102/sv-candidate.json')
root=p.parent/'nelson-source-coverage-20270101'
methods=read(root/'methods.json');translations=read(root/'translations.json')
ledger=read(web/'ledger.json');prior={x['source']:x for x in ledger}
reviewed_templates=read(p/'reviewed-templates.json')
reviewed_expected=read(p/'reviewed-expected.json')
reviewed_wrong=read(p/'reviewed-wrong.json')
reviewed_context=read(p/'reviewed-context.json')
reviewed_technical=read(p/'reviewed-technical.json')
reviewed_other=read(p/'reviewed-other.json')
reviewed_prior=read(p/'reviewed-prior.json')
reviewed_qa=read(p/'reviewed-qa.json')
bystrip=collections.defaultdict(list)
for k in methods:bystrip[k.strip()].append(k)
out={};provenance=[];changes=[];po=polib.POFile()
po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k in source:
 v=base[k];method=prior[k]['method'];match=None
 if methods.get(k)=='reviewed-override':
  v=translations[k];match=k;method='upstream-reviewed'
 elif k not in methods and len(bystrip[k.strip()])==1:
  m=bystrip[k.strip()][0]
  if methods[m]=='reviewed-override':
   # Preserve the source's leading and trailing whitespace exactly.
   left=k[:len(k)-len(k.lstrip())];right=k[len(k.rstrip()):]
   v=left+translations[m].strip()+right;match=m;method='upstream-reviewed-whitespace'
 # Repair a recurring grammatical error in the input-argument diagnostics.
 scalar=re.fullmatch(r'Input argument #(\d+): scalar expected\.',k)
 if scalar:
  v=f'Indataargument #{scalar.group(1)}: en skalär förväntades.'
  method='reviewed-input-scalar'
 # Preserve boundary whitespace used when diagnostic fragments are concatenated.
 if k.strip():
  left=k[:len(k)-len(k.lstrip())];right=k[len(k.rstrip()):]
  fixed=left+v.strip()+right
  if fixed!=v:
   v=fixed
 if k in reviewed_templates:
  v=reviewed_templates[k];method='reviewed-template'
 if k in reviewed_expected:
  v=reviewed_expected[k];method='reviewed-expected'
 if k in reviewed_wrong:
  v=reviewed_wrong[k];method='reviewed-wrong'
 if k in reviewed_context:
  v=reviewed_context[k];method='reviewed-context'
 if k in reviewed_technical:
  v=reviewed_technical[k];method='reviewed-technical'
 if k in reviewed_other:
  v=reviewed_other[k];method='reviewed-other'
 if k in reviewed_prior:
  v=reviewed_prior[k];method='reviewed-prior'
 if k in reviewed_qa:
  v=reviewed_qa[k];method='reviewed-qa'
 out[k]=v
 provenance.append({'source':k,'target':v,'method':method,'upstream_match':match})
 if v!=base[k]:
  changes.append({'source':k,'before':base[k],'after':v})
  po.append(polib.POEntry(msgid=k,msgstr=v))
assert out.keys()==source.keys()
write(p/'sv-candidate.json',out);write(p/'ledger.json',provenance);write(p/'changes.json',changes)
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
print('Source keys',len(out),'changed',len(changes),'provenance',dict(collections.Counter(x['method'] for x in provenance)))
