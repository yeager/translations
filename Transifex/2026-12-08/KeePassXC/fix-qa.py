import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent
RES={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 '&Open Database…':'Ö&ppna databas…','Open &URL':'Öppna &webbadress','E&mpty recycle bin':'Tö&m papperskorg',
 'Twofish:  256 Bit':'Twofish: 256 bitar','AES:  256 Bit':'AES: 256 bitar',
 'The database you are trying to open was most likely\ncreated by a newer version of KeePassXC.\n\nYou can try to open it anyway, but it may be incomplete\nand saving any changes may incur data loss.\n\nWe recommend you update your KeePassXC installation.':'Databasen du försöker öppna skapades troligen\nav en nyare version av KeePassXC.\n\nDu kan ändå försöka öppna den, men den kanske inte är komplett\noch om du sparar ändringar kan data gå förlorade.\n\nVi rekommenderar att du uppdaterar KeePassXC.',
}
all=[]
for slug,rid in RES.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text())
 for x in rows:
  if x['source'] in fix and x['target']!=fix[x['source']]:x['target_before_qa_fix']=x['target'];x['target']=fix[x['source']];x['reviewed_this_pass']=True;all.append(x)
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','PO-Revision-Date':'2026-12-08 00:00+0100','Last-Translator':'Swedish l10n reviewers','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
# ensure known UI errors are corrected and persisted
T=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
s=requests.Session()
for slug,rid in RES.items():
 rows=json.loads(((B/slug)/'rows.json').read_text());ch=[x for x in rows if 'target_before_qa_fix' in x]
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in ch[i:i+75]]},timeout=120);q.raise_for_status()
 print(slug,'QA fixes:',len(ch))
