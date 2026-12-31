import sys,pathlib,json,polib,time,re,collections
sys.path.insert(0,'local-l10n-review-20261228')
from weblate_api import request
p=pathlib.Path(__file__).resolve().parent
repo=pathlib.Path('/tmp/peach-source-review-20261231')
def flat(d,k=''):
 out={}
 for a,b in d.items():
  if isinstance(b,dict):out.update(flat(b,k+a+'.'))
  elif isinstance(b,str):out[k+a]=b
 return out
report={};candidates=[]
for c in ['navigation','catalog','cleanup','follow','manage','onboarding','settings','shell','cli']:
 r=request('GET',f'/api/translations/peach/{c}/sv/file/',params={'format':'po'})
 (p/(c+'.po')).write_bytes(r.content)
 po=polib.pofile(r.content.decode('utf-8-sig'))
 en=flat(json.loads((repo/f'resources/locales/en/{c}.json').read_text()))
 zh=flat(json.loads((repo/f'resources/locales/zh-CN/{c}.json').read_text()))
 matched=0;unmatched=0
 for e in po:
  if e.obsolete:continue
  k=e.msgctxt
  if not k or zh.get(k)!=e.msgid or k not in en:unmatched+=1;continue
  matched+=1
  if not e.msgstr:continue
  a=en[k];b=e.msgstr
  reasons=[]
  if re.search(r'\b(?:FANBOX|JavDB|GitHub|CloudDrive|Peach|PikPak|Iwara|Windows|Docker|Python|Linux|SMB|API|ChatGPT) (?:verifierings|inloggnings|inställnings|data|konto|server|katalog|token|sida|lösenords|anslutnings|autentiserings|åtkomst)\w*',b):reasons.append('brand-compound')
  if a==b and len(re.findall(r'[A-Za-z]+',a))>=4:reasons.append('english-identical')
  if re.search(r'\b(?:the the|and and)\b',b,re.I):reasons.append('repeated-word')
  if re.search(r'\b(?:en alternativ|ett katalog|en lösenord|ett inställning|den senaste logg|FANBOX verifierings|JavDB verifierings)\b',b,re.I):reasons.append('grammar')
  if reasons:candidates.append({'component':c,'key':k,'english':a,'chinese':e.msgid,'swedish':b,'reasons':reasons})
 report[c]={'entries':len(po),'matched':matched,'unmatched':unmatched}
 print(c,matched,unmatched,flush=True);time.sleep(2)
(p/'report.json').write_text(json.dumps(report,indent=2)+'\n')
(p/'candidates.json').write_text(json.dumps(candidates,ensure_ascii=False,indent=2)+'\n')
