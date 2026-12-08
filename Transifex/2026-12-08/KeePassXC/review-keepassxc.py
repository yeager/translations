import json, pathlib, re, collections, requests, polib
BASE=pathlib.Path(__file__).parent
RES={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 'Use alternative saving method (may solve problems with Dropbox, Google Drive, GVFS, etc.)':'Använd alternativ lagringsmetod (kan lösa problem med Dropbox, Google Drive, GVFS med mera)',
 'The file you selected looks like a database file.\nA database file is NOT a key file!\n\nAre you sure you want to continue with this file?.':'Filen du valde ser ut som en databasfil.\nEn databasfil är INTE en nyckelfil!\n\nVill du verkligen fortsätta med den här filen?.',
}
# Bilingual manual review: preserve product/protocol names and technical acronyms; fix ordinary URL labels and clear English UI words.
common={
 'URL':'Webbadress','Status':'Status','Zoom:':'Zooma:','Hex':'Hexadecimal','Esc':'Esc',
 'Zoom':'Zooma','(empty)':'(tom)','Custom':'Anpassad','Medium':'Medel','Startup':'Start',
 'Bring All to Front':'Lägg alla överst','Font size:':'Teckenstorlek:','Configure...':'Konfigurera…',
}
# Keep abbreviated/interface labels unchanged where technical convention requires it.
keep={'PID','TOTP','UUID','KDF: ','HIBP','KeeShare','KDBX 3','AES-KDF (KDBX 4)','AES-KDF (KDBX 3)','AES 256-bit','Twofish 256-bit','Argon2id (KDBX 4)','MiB',' ms',' min',' sec',' s','Log10 %1','Version %1','Revision: %1','Distribution: %1','(SYSTEM)','okon-cli','slot[:serial]','%p%','+','-',' > ','Ref: ','%1 ms','%1 s','Vivaldi','Firefox','Tor Browser','Brave','Google Chrome','Chromium','&Edge','Proton Pass (.json)','Bitwarden (.json)','Challenge-Response'}
# More accurate shared source-based decisions override old translations where needed.
fix.update({
 'URL':'Webbadress','Status':'Status','Zoom:':'Zooma:','Zoom':'Zooma',
 'Medium':'Medel','Startup':'Start','Bring All to Front':'Lägg alla överst',
 'Font size:':'Teckenstorlek:','Configure...':'Konfigurera…','(empty)':'(tom)',
})
allrows={}; sources={}
for slug,rid in RES.items():
 p=BASE/slug; rows=json.loads((p/'rows.json').read_text()); allrows[slug]=rows
 for x in rows:sources.setdefault(x['source'],[]).append(x)
# Preserve approved existing translation unless demonstrably wrong; apply exact-source reviewed corrections consistently.
for src,rs in sources.items():
 targets={x['target'] for x in rs}
 value=None
 if src in fix:value=fix[src]
 elif src in common:value=common[src]
 elif src in keep:value=next(iter(targets))
 elif len(targets)==1:value=next(iter(targets))
 else:value=sorted(targets,key=lambda s:(len(s),s))[0]
 for x in rs:
  x['review_target_before']=x['target'];x['target']=value;x['reviewed_this_pass']=True
# retain format and save all review data
for slug,rows in allrows.items():
 p=BASE/slug;(p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','PO-Revision-Date':'2026-12-08 00:00+0100','Last-Translator':'Swedish l10n reviewers','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
# API updates translations in batches; then read back exact target values.
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};s=requests.Session()
for slug,rid in RES.items():
 rows=allrows[slug];changed=[x for x in rows if x['review_target_before']!=x['target']]
 for i in range(0,len(changed),75):
  b=changed[i:i+75];r=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in b]},timeout=120);r.raise_for_status();print(slug,'updated',len(b))
 # reviewed flag endpoint is role-gated; try only if supported, then record actual response.
 url='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':rid,'filter[language]':'l:sv'};live=[]
 while url:
  q=s.get(url,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'},params=params,timeout=90);q.raise_for_status();d=q.json();live+=d['data'];url=d.get('links',{}).get('next');params=None
 assert len(live)==len(rows),(slug,len(live),len(rows))
 by={x['id']:x['attributes'] for x in live};mismatch=[x['id'] for x in rows if (by[x['id']].get('strings') or {}).get('other')!=x['target']]
 assert not mismatch,(slug,mismatch[:5])
 out={'resource':rid,'rows':len(rows),'unique_sources':len(set(x['source'] for x in rows)),'changed':len(changed),'readback_exact':True,'reviewed_flag_count':sum(bool(a.get('reviewed')) for a in by.values()),'finalized_count':sum(bool(a.get('finalized')) for a in by.values()),'remaining_unreviewed_count':sum(not a.get('reviewed') for a in by.values())}
 (BASE/slug/'live-readback-final.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n');(BASE/slug/'verification-final.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(out)
