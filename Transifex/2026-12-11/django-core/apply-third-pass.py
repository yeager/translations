import json
from pathlib import Path
import requests
D=Path(__file__).parent; p=D/'live-rows.json'; rows=json.loads(p.read_text())
changes={
('admin','Today'):{'other':'I dag'},
('admin-js','%s selected option not visible'):{'one':'%s markerat alternativ visas inte','other':'%s markerade alternativ visas inte'},
('core','Jan.'):{'other':'jan'},('core','Feb.'):{'other':'feb'},('core','Aug.'):{'other':'aug'},('core','Sept.'):{'other':'sep'},('core','Oct.'):{'other':'okt'},('core','Nov.'):{'other':'nov'},('core','Dec.'):{'other':'dec'},
('admindocs','To install bookmarklets, drag the link to your bookmarks toolbar, or right-click the link and add it to your bookmarks. Now you can select the bookmarklet from any page in the site.'):{'other':'För att installera smarta bokmärken drar du länken till bokmärkesfältet eller högerklickar på den och lägger till den bland dina bokmärken. Sedan kan du välja det smarta bokmärket på alla sidor på webbplatsen.'},
('core','Ensure this value has at least %(limit_value)d character (it has %(show_value)d).'):{'one':'Värdet måste innehålla minst %(limit_value)d tecken (nuvarande längd: %(show_value)d).','other':'Värdet måste innehålla minst %(limit_value)d tecken (nuvarande längd: %(show_value)d).'},
('core','Ensure this value has at most %(limit_value)d character (it has %(show_value)d).'):{'one':'Värdet får innehålla högst %(limit_value)d tecken (nuvarande längd: %(show_value)d).','other':'Värdet får innehålla högst %(limit_value)d tecken (nuvarande längd: %(show_value)d).'},
('core','Ensure that there are no more than %(max)s digit in total.'):{'one':'Ange högst %(max)s siffra totalt.','other':'Ange högst %(max)s siffror totalt.'},
('core','Ensure that there are no more than %(max)s decimal place.'):{'one':'Ange högst %(max)s decimal.','other':'Ange högst %(max)s decimaler.'},
('core','Ensure that there are no more than %(max)s digit before the decimal point.'):{'one':'Ange högst %(max)s siffra före decimalavskiljaren.','other':'Ange högst %(max)s siffror före decimalavskiljaren.'},
('core','Ensure this filename has at most %(max)d character (it has %(length)d).'):{'one':'Filnamnet får innehålla högst %(max)d tecken (nuvarande längd: %(length)d).','other':'Filnamnet får innehålla högst %(max)d tecken (nuvarande längd: %(length)d).'},
('core','Please submit at most %(num)d form.'):{'one':'Skicka in högst %(num)d formulär.','other':'Skicka in högst %(num)d formulär.'},
('core','Please submit at least %(num)d form.'):{'one':'Skicka in minst %(num)d formulär.','other':'Skicka in minst %(num)d formulär.'},
('admin','The password reset link was invalid, possibly because it has already been used.  Please request a new password reset.'):{'other':'Länken för lösenordsåterställning är ogiltig, kanske för att den redan har använts. Begär en ny återställning av lösenordet.'},
('admindocs','To install bookmarklets, drag the link to your bookmarks toolbar, or right-click the link and add it to your bookmarks. Now you can select the bookmarklet from any page in the site.'):{'other':'För att installera smarta bokmärken drar du länken till bokmärkesfältet eller högerklickar på den och lägger till den bland dina bokmärken. Sedan kan du välja det smarta bokmärket på alla sidor på webbplatsen.'},
}
bykey={}
for r in rows:bykey.setdefault((r['resource'],r['key']),[]).append(r)
proposed={}
for (res,key),new in changes.items():
 cand=bykey.get((res,key),[])
 if len(cand)!=1:raise SystemExit(f'Expected unique row, got {len(cand)} for {res}: {key}')
 r=cand[0]; proposed[r['translation_id']]={'row':r,'before':r['target_forms'],'after':new,'key':key,'resource':res}
# Verify the ID mapping and avoid changing reviewer-protected translations.
env=Path.home()/'.config/l10n/transifex.env';token=next(x.split('=',1)[1].strip() for x in env.read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations';pending={};receipt=[]
for tid,c in proposed.items():
 r=s.get(base+'/'+tid,timeout=60);r.raise_for_status();attrs=r.json()['data']['attributes'];current=attrs.get('strings') or {}
 if current==c['after']:
  c['row']['target_forms']=current;receipt.append({'id':tid,'status':'already-correct','after':current});continue
 if attrs.get('reviewed'):
  c['row']['target_forms']=current;receipt.append({'id':tid,'status':'reviewer-protected','after':current});continue
 if current!=c['before']:raise SystemExit(f'Live state changed unexpectedly: {tid}')
 pending[tid]=c
s.headers['Content-Type']='application/vnd.api+json;profile="bulk"';groups={}
for tid,c in pending.items():groups.setdefault(tid.split(':s:',1)[0],[]).append({'id':tid,'type':'resource_translations','attributes':{'strings':c['after']}})
for resource,data in groups.items():
 r=s.patch(base,json={'data':data},timeout=120)
 if not r.ok:print(r.status_code,r.text);r.raise_for_status()
s.headers.pop('Content-Type',None)
for tid,c in pending.items():
 r=s.get(base+'/'+tid,timeout=60);r.raise_for_status();actual=r.json()['data']['attributes'].get('strings') or {}
 if actual!=c['after']:raise SystemExit('Readback mismatch: '+tid)
 c['row']['target_forms']=actual;receipt.append({'id':tid,'status':'updated-readback-verified','before':c['before'],'after':actual})
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'third-pass-receipt.json').write_text(json.dumps({'project':'o:django:p:django','language':'l:sv','corrections':receipt},ensure_ascii=False,indent=2)+'\n')
print('Updated:',len(pending),'already correct:',sum(x['status']=='already-correct' for x in receipt),'reviewer-protected:',sum(x['status']=='reviewer-protected' for x in receipt))
