import json, re, subprocess
from pathlib import Path
import requests, polib
base=Path(__file__).parent
rid='o:nextcloud:p:nextcloud-user-documentation:r:user-manual-locale-source-files-federated-cloud-sharing-pot--master'
token=next(line.split('=',1)[1].strip() for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
def get_all(path,params):
 url='https://rest.api.transifex.com/'+path; out=[]
 while url:
  r=s.get(url,params=params,timeout=60); r.raise_for_status(); page=r.json(); out.extend(page['data']); url=page.get('links',{}).get('next'); params=None
 return out
ss=get_all('resource_strings',{'filter[resource]':rid}); sm={x['id']:x for x in ss}; tt=get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})
rows=[]
for t in tt:
 a=sm[t['relationships']['resource_string']['data']['id']]['attributes']; v=t['attributes']
 rows.append({'id':t['id'],'resource':rid,'key':a.get('key'),'source':(a.get('strings')or{}).get('other',''),'target_before':(v.get('strings')or{}).get('other',''),'reviewed_before':v.get('reviewed',False),'context':a.get('context'),'comment':a.get('developer_comment'),'occurrences':a.get('occurrences')})
(base/'before.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Complete, line-reviewed Swedish strings. Keep product names and markup intact.
targets=[
'Använd federerad delning',
'Federerad delning gör att du kan montera fildelningar från fjärrservrar med Nextcloud och på så sätt skapa ett eget moln av Nextcloud-servrar. Du kan skapa direkta delningslänkar till användare på andra Nextcloud-servrar.',
'Skapa en ny federerad delning',
'Federerad delning är aktiverad som standard i nya eller uppgraderade Nextcloud-installationer. Följ stegen nedan för att skapa en ny delning med andra Nextcloud- eller ownCloud 9+-servrar:',
'Gå till sidan ``Filer`` och klicka på ikonen **Dela** för filen eller mappen som du vill dela. Ange fjärranvändarens användarnamn och serveradress i sidofältet i formatet: ``<username>@<oc-server-url>``. Formuläret bekräftar automatiskt adressen medan du skriver och märker den som ”fjärranvändare”. Klicka på etiketten.',
'När din lokala Nextcloud-server har upprättat en anslutning med fjärrservern visas en bekräftelse. Det enda tillgängliga delningsalternativet är **Kan redigera**.',
'Klicka när som helst på knappen **Dela** för att se vem du har delat filen med. Ta bort en länkad delning genom att klicka på papperskorgsikonen. Detta kopplar bara bort delningen och raderar inga filer.',
'Skapa en ny federerad molndelning via e-post',
'Använd den här metoden när du delar med användare på ownCloud version 8.x eller äldre.',
'Om du inte känner till användarnamnet eller serveradressen kan du låta Nextcloud skapa länken åt dig och skicka den via e-post till mottagaren.',
'När mottagaren får e-postmeddelandet behöver hen följa några steg för att slutföra delningen. Först öppnar hen länken i en webbläsare och klickar sedan på knappen **Lägg till i din Nextcloud**.',
'Knappen **Lägg till i din Nextcloud** ändras till ett formulärfält. Mottagaren anger URL:en till sin Nextcloud- eller ownCloud-server i fältet och trycker på returtangenten eller klickar på pilen.',
'Därefter visas en dialogruta där mottagaren ombeds bekräfta. Klicka på knappen **Lägg till fjärrdelning** för att slutföra.',
'Ta när som helst bort den länkade delningen genom att klicka på papperskorgsikonen. Det kopplar bara bort delningen; inga filer raderas.'
]
assert len(rows)==len(targets)==14,(len(rows),len(targets))
for row,target in zip(rows,targets): row['target']=target; row['target_other']=target; row['reviewed_this_pass']=True; row['review_flag_status']='not_available_translator_role'
# Verify angle/percent placeholders and inline code and bold marker counts.
for row in rows:
 for pattern in [r'<[^>]+>',r'%\d+',r'``[^`]+``',r'\*\*']:
  assert len(re.findall(pattern,row['source']))==len(re.findall(pattern,row['target'])),(row['key'],pattern,re.findall(pattern,row['source']),re.findall(pattern,row['target']))
(base/'reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Save all row targets immediately via Transifex bulk API.
headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
data=[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in rows]
for off in range(0,len(data),50):
 r=requests.patch('https://rest.api.transifex.com/resource_translations',headers=headers,json={'data':data[off:off+50]},timeout=90)
 if not r.ok: raise RuntimeError(f'Transifex write failed {r.status_code}: {r.text[:1500]}')
# Exact readback before receipt.
actual={x['id']:x['attributes'] for x in get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})}
for x in rows:
 a=actual[x['id']];x['readback_verified']=(a.get('strings')or{}).get('other')==x['target'];x['reviewed_after']=a.get('reviewed',False)
 if not x['readback_verified']: raise RuntimeError('API readback mismatch '+x['id'])
(base/'after.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Build a valid PO with standard Swedish header.
po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud user documentation','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-07 23:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish'}
for x in rows: po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
po.save(str(base/'federated-cloud-sharing.sv.po'))
m=subprocess.run(['msgfmt','--check','--statistics',str(base/'federated-cloud-sharing.sv.po')],capture_output=True,text=True);m.check_returncode();(base/'msgfmt.txt').write_text(m.stdout+m.stderr)
rec={'project':'Nextcloud user documentation','resource':rid,'language':'sv','date':'2026-12-07','reviewed_strings':len(rows),'changed_strings':sum(x['target_before']!=x['target'] for x in rows),'newly_completed':sum(not x['target_before'] for x in rows),'readback_verified':all(x['readback_verified'] for x in rows),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex translator role cannot set reviewer flag; text saved and exact values verified by API readback.','rows':rows}
(base/'review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
(base/'report.md').write_text(f"# Federerad fildelning — svensk radgranskning\n\nGranskade alla {len(rows)} rader. Ändrade {rec['changed_strings']} rader och fyllde i {rec['newly_completed']} tomma översättningar. Samtliga värden verifierades genom exakt återläsning från Transifex API.\n\nPlatshållare, inline-kod och formateringsmarkörer kontrollerades. Reviewer-flaggan kan inte sättas med tillgänglig Transifex-roll.\n")
print('SAVED',len(rows),'CHANGED',rec['changed_strings'],'COMPLETED',rec['newly_completed'],'READBACK',sum(x['readback_verified'] for x in rows),'REVIEWED_FLAG',sum(x['reviewed_after'] for x in rows),'MSGFMT',m.returncode)
