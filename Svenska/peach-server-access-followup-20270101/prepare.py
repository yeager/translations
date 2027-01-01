from pathlib import Path
import json,copy,hashlib,polib
r=Path(__file__).resolve().parent
raw=(r/'original.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()==(r/'baseline.sha256').read_text().strip()
data=json.loads(raw)
changes=[
 ('errors.scrapingAccess.browserUnavailable','Installationen saknar en tillgänglig webbläsare för hämtning. Konfigurera autentiseringsuppgifter för källor som stöds under Källor och autentiseringsuppgifter.','Installationen har ingen webbläsare som stöds för datainsamling. Konfigurera autentiseringsuppgifter för källor som stöds under Källor och autentiseringsuppgifter.','This deployment has no supported scraping browser. Configure credentials for supported sources in Sources.'),
 ('api.feeds.publicHttpsRequired','Prenumerationsadressen måste vara en HTTPS-adress som löses till en offentlig IP-adress.','Prenumerationsadressen måste använda HTTPS och ha ett domännamn som kan slås upp till en offentlig IP-adress.','The subscription address must be an HTTPS address that resolves to the public internet.')
]
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
ledger=[]
for key,before,after,en in changes:
 parts=key.split('.');node=data
 for k in parts[:-1]:node=node[k]
 assert node[parts[-1]]==before,key
 node[parts[-1]]=after
 ledger.append(dict(key=key,before=before,after=after,english=en))
 p.append(polib.POEntry(msgctxt=key,msgid=en,msgstr=after))
(r/'submitted.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
(r/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
p.save(str(r/'focused.po'))
(r/'text.txt').write_text('\n'.join(e.msgstr for e in p)+'\n')
