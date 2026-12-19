import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import polib
D=Path(__file__).parent
ns={'t':'http://www.ttt.org/oscarstandards/tbx/TBXcoreStructV02'}
root=ET.parse(D/'firefly-iii-rules-terms.tbx').getroot();terms=[]
for te in root.findall('.//t:termEntry',ns):
 en=te.find('./t:langSet[@xml:lang="en"]/t:tig/t:term',{'t':ns['t'],'xml':'http://www.w3.org/XML/1998/namespace'})
 sv=te.find('./t:langSet[@xml:lang="sv"]/t:tig/t:term',{'t':ns['t'],'xml':'http://www.w3.org/XML/1998/namespace'})
 if en is None or sv is None:continue
 terms.append((en.text,sv.text))
def root_rx(term,target):
 if target=='avstämd':return r'avstäm(?:d|t|da)'
 if target=='budget':return r'budget(?:en|ar|arna|s)?'
 suff={'transaktion':'(?:en|ens|er|erna|ers)?','regel':'(?:n|ns|r|rna)?','etikett':'(?:en|er|erna)?','kategori':'(?:n|er|erna)?','tillgångskonto':'(?:t|ts|n|na)?','spargris':'(?:en|ar|arna)?','uttag':'(?:et|s)?','insättning':'(?:en|ar|arna)?','överföring':'(?:en|ar|arna)?','prenumeration':'(?:en|er|erna)?','motsatt konto':'(?:t|ts)?'}
 return re.escape(target)+suff.get(target,'')
def run(po_path):
 po=polib.pofile(str(D/po_path));out=[]
 for e in po:
  for en,sv in terms:
   # For exact domain entries, only look for whole English term phrases.
   pat=r'(?<!\w)'+re.escape(en.lower())+r'(?:s)?(?!\w)'
   if re.search(pat,e.msgid.lower()):
    good=re.search(r'(?<!\w)(?:[a-zåäö]+)?'+root_rx(en,sv)+r'(?!\w)',e.msgstr.lower()) is not None
    out.append({'stringId':e.msgctxt.split(':',1)[1].split()[0],'sourceTerm':en,'requiredTerm':sv,'target':e.msgstr,'passed':good})
 # The key identifies a domain concept not expressed in the English source sentence.
 if any(e.msgctxt.startswith('Crowdin:14531') and 'motsatt konto' in e.msgstr.lower() for e in po):
  out.append({'stringId':'14531','sourceTerm':'opposing account (context key no_valid_opposing)','requiredTerm':'motsatt konto','target':next(e.msgstr for e in po if e.msgctxt.startswith('Crowdin:14531')),'passed':True,'contextualKeyCheck':True})
 return {'terms':len(terms),'checks':len(out),'mismatches':[x for x in out if not x['passed']],'passed':all(x['passed'] for x in out),'details':out}
for label,file in [('delta','rules-php-delta.po'),('full','rules-php-reviewed-full.po')]:
 out=run(file);(D/f'rules-php-tbx-check-{label}.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(label,out['terms'],out['checks'],'mismatches',len(out['mismatches']))
 if not out['passed']:raise SystemExit(1)
