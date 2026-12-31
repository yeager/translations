import sys,pathlib,json,polib,time,re,collections
sys.path.insert(0,'local-l10n-review-20261228')
from weblate_api import request
p=pathlib.Path(__file__).resolve().parent
candidates=[];report={}
for c in ['navigation','catalog','cleanup','follow','manage','onboarding','settings','shell','cli']:
 r=request('GET',f'/api/translations/peach/{c}/en/file/',params={'format':'po'})
 (p/(c+'-en.po')).write_bytes(r.content)
 en={(e.msgctxt,e.msgid):e.msgstr for e in polib.pofile(r.content.decode('utf-8-sig')) if not e.obsolete}
 po=polib.pofile(str(p/(c+'.po')));matched=0
 for e in po:
  if e.obsolete:continue
  a=en.get((e.msgctxt,e.msgid));b=e.msgstr
  if not a or not b:continue
  matched+=1;reasons=[]
  if re.search(r'\b(?:FANBOX|JavDB|GitHub|CloudDrive|Peach|PikPak|Iwara|Windows|Docker|Python|Linux|SMB|API|ChatGPT) (?:verifierings|inloggnings|inställnings|data|konto|server|katalog|token|sida|lösenords|anslutnings|autentiserings|åtkomst)\w*',b):reasons.append('brand-compound')
  if a==b and len(re.findall(r'[A-Za-z]+',a))>=4:reasons.append('english-identical')
  if re.search(r'\b(?:the the|and and)\b',b,re.I):reasons.append('repeated-word')
  if re.search(r'\b(?:en alternativ|ett katalog|en lösenord|ett inställning|den senaste logg)\b',b,re.I):reasons.append('grammar')
  if reasons:candidates.append({'component':c,'key':e.msgctxt,'english':a,'chinese':e.msgid,'swedish':b,'reasons':reasons})
 report[c]={'matched_live_reference':matched,'total':len(po)}
 print(c,matched,flush=True);time.sleep(2)
(p/'live-reference-report.json').write_text(json.dumps(report,indent=2)+'\n')
(p/'live-candidates.json').write_text(json.dumps(candidates,ensure_ascii=False,indent=2)+'\n')
