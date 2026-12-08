import json,pathlib,requests,polib
B=pathlib.Path(__file__).parent;R={'develop':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--develop','stable-2.8':'o:keepassxc:p:keepassxc:r:share-translations-keepassxc-en-ts--master'}
fix={
 ('BrowserSettingsWidget','Do not ask permission for HTTP Basic Auth'):'Fråga inte om behörighet för HTTP Basic Auth',
 ('BrowserSettingsWidget','Update native messaging manifest files at startup'):'Uppdatera manifestfilerna för inbyggd meddelandehantering vid start',
 ('BrowserSettingsWidget','Use a custom proxy location if you installed a proxy manually.'):'Använd en anpassad proxysökväg om du har installerat proxyn manuellt.',
 ('BrowserSettingsWidget:Meant is the proxy for KeePassXC-Browser','Use a custom proxy location:'):'Använd en anpassad proxysökväg:',
 ('BrowserSettingsWidget','Custom proxy location field'):'Fält för anpassad proxysökväg',
 ('BrowserSettingsWidget','Use a custom browser configuration location:'):'Använd en anpassad sökväg för webbläsarkonfiguration:',
 ('BrowserSettingsWidget','Config Location:'):'Konfigurationssökväg:',
 ('BrowserSettingsWidget','Custom browser location field'):'Fält för anpassad webbläsarsökväg',
 ('BrowserSettingsWidget','Browse for custom browser path'):'Välj anpassad webbläsarsökväg',
 ('BrowserSettingsWidget','Select custom proxy location'):'Välj en anpassad proxysökväg',
 ('BrowserSettingsWidget','Allow keepassxc-proxy to list all entries with their title, URL and UUID in connected databases.'):'Tillåt keepassxc-proxy att lista alla poster med titel, webbadress och UUID i anslutna databaser.',
 ('BrowserSettingsWidget','<b>Error:</b> The installed proxy executable is missing from the expected location: %1<br/>Please set a custom proxy location in the advanced settings or reinstall the application.'):'<b>Fel:</b> Den installerade proxyprogrammfilen saknas på den förväntade platsen: %1<br/>Ange en anpassad proxysökväg under fliken Avancerat eller installera om programmet.',
 ('BrowserSettingsWidget','Allows using insecure http://localhost with passkeys for testing purposes.'):'Tillåter användning av http://localhost (osäkert) med passnycklar vid testning.',
 ('CloneDialog','Clone Entry Options'):'Alternativ för att klona posten',
 ('CsvImportWidget','Column Association'):'Kolumnmappning',
}
token=next(x.split('=',1)[1].strip() for x in (pathlib.Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'};ledger=[]
for slug,rid in R.items():
 p=B/slug;rows=json.loads((p/'rows.json').read_text());ch=[]
 for n,x in enumerate(rows[300:350],301):
  old=x['target'];v=fix.get((x['context'],x['source']),old)
  if v!=old:x['target']=v;x['target_batch_301_350_before']=old;ch.append(x)
  ledger.append({'row':n,'resource':slug,'id':x['id'],'context':x['context'],'source':x['source'],'target':v,'decision':'retained after bilingual review' if v==old else 'corrected after bilingual review','changed':v!=old})
 (p/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
 po.save(str(p/'keepassxc-reviewed.sv.po'));(p/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
 for i in range(0,len(ch),75):
  q=s.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':[{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}} for x in ch[i:i+75]]},timeout=90);q.raise_for_status()
 print(slug,'reviewed',50,'rows, changed',len(ch))
path=B/'bilingual-review-ledger.json';prior=json.loads(path.read_text());prior.extend(ledger);path.write_text(json.dumps(prior,ensure_ascii=False,indent=2)+'\n')
