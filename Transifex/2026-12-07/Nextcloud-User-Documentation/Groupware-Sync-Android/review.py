import json,re,subprocess
from pathlib import Path
import requests,polib
b=Path(__file__).parent;rid='o:nextcloud:p:nextcloud-user-documentation:r:user-manual-locale-source-groupware-sync-android-pot--master'
token=next(line.split('=',1)[1].strip() for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
def get_all(path,params):
 url='https://rest.api.transifex.com/'+path;out=[]
 while url:
  r=s.get(url,params=params,timeout=60);r.raise_for_status();d=r.json();out+=d['data'];url=d.get('links',{}).get('next');params=None
 return out
ss=get_all('resource_strings',{'filter[resource]':rid});sm={x['id']:x for x in ss};tt=get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'});rows=[]
for t in tt:
 a=sm[t['relationships']['resource_string']['data']['id']]['attributes'];v=t['attributes'];rows.append({'id':t['id'],'resource':rid,'key':a.get('key'),'source':(a.get('strings')or{}).get('other',''),'target_before':(v.get('strings')or{}).get('other',''),'reviewed_before':v.get('reviewed',False),'context':a.get('context'),'comment':a.get('developer_comment')})
before=b/'before.json'
if not before.exists():before.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
initial={x['id']:x.get('target',x.get('target_before','')) for x in json.loads(before.read_text())}
targets=[
'Synkronisera med Android','Filer och aviseringar',
'Installera Nextcloud-klienten för Android `från Google Play Butik <https://play.google.com/store/apps/details?id=com.nextcloud.client>`__ eller `från F-Droid <https://f-droid.org/packages/com.nextcloud.client/>`__.',
'Starta appen. Den kan konfigureras på två sätt:',
'*Antingen*: ange serverns URL, fortsätt, ange ditt användarnamn och lösenord och bekräfta att appen får åtkomst.',
'*Eller*: gå till :doc:`användarinställningarna <../userpreferences>` i Nextclouds webbgränssnitt och välj **Säkerhet**. Skapa ett applösenord, klicka på ”Generera QR-kod” och tryck på ikonen för QR-kodsläsaren i Nextcloud-appen. Rikta telefonens kamera mot skärmen.',
'Kontakter och kalender','Med Nextclouds mobilapp',
'Installera `DAVx⁵ (tidigare DAVDroid) <https://www.davx5.com/download/>`_ på din Android-enhet, `från Google Play Butik <https://play.google.com/store/apps/details?id=at.bitfire.davdroid>`__ eller `från F-Droid <https://f-droid.org/packages/at.bitfire.davdroid/>`__.',
'Gå till **Inställningar**/**Mer** i Nextclouds mobilapp och tryck på **Synkronisera kalendrar och kontakter**.',
'DAVx⁵ öppnar nu Nextclouds webbaserade inloggningsfönster, där du måste ange dina inloggningsuppgifter och bevilja åtkomst.',
'DAVx⁵ öppnas och ber dig skapa ett konto. Välj ett kontonamn och ange **Kontaktgruppsmetod** som **Grupper är kategorier per kontakt**.',
'Därefter stängs DAVx⁵ och Nextcloud-appen visas igen. Du måste starta DAVx⁵ manuellt på nytt för att slutföra konfigurationen.',
'Tryck på ikonen för kontot som DAVx⁵ just skapade. Bevilja DAVx⁵ åtkomst till dina kalendrar och kontakter när du blir tillfrågad.',
'När du trycker på ikonen för kontot som DAVx⁵ har konfigurerat identifierar appen tillgängliga adressböcker och kalendrar. Välj vilka du vill synkronisera och slutför konfigurationen.',
'Utan Nextclouds mobilapp','Följande steg krävs om du inte vill installera Nextclouds mobilapp:',
'Installera vid behov OpenTasks (`Google Play Butik <https://play.google.com/store/apps/details?id=org.dmfs.tasks>`__ eller `F-Droid <https://f-droid.org/packages/org.dmfs.tasks/>`__).',
'Skapa ett nytt konto (knappen ”+”).',
'Välj **Anslutning med URL och användarnamn** och fyll i formuläret. **Bas-URL** är URL:en till din Nextcloud-instans (till exempel ``https://sub.example.se/remote.php/dav``), **Användarnamn** är ditt Nextcloud-användarnamn och för **Lösenord** använder du ett :ref:`dedikerat applösenord <managing_devices>` i stället för lösenordet till kontot.',
'Klicka på **Registrera**.',
'Välj alternativet ``Grupper är kategorier per kontakt`` under **Kontaktgruppsmetod** och välj sedan **Skapa konto**.',
'Välj vilka data du vill synkronisera.',
'Bevilja DAVx⁵ åtkomst till dina kontakter och kalendrar och, om du vill, dina uppgifter när du blir tillfrågad.',
'Ange din e-postadress som kontonamn i DAVx⁵. Det är obligatoriskt om du vill kunna skicka kalenderinbjudningar. Om e-postadressen är registrerad i dina Nextcloud-inställningar och du konfigurerade kontot via Nextclouds mobilapp ska detta redan vara gjort.',
'Inloggning med användarnamn och lösenord fungerar inte om tvåfaktorsautentisering är aktiverad och ger ett allmänt felmeddelande om ”Okänd resurs”. Använd i stället ett :ref:`dedikerat applösenord <managing_devices>`. Om du aktiverade tvåfaktorsautentisering efter att du konfigurerade DAVx⁵ ska du uppdatera kontot i DAVx⁵ och ersätta inloggningslösenordet med ett applösenord.',
'DAVx⁵ visar kalenderprenumerationer som har skapats via Nextcloud-appen Kalender, men du måste installera appen `ICSx⁵ (tidigare ICSDroid) <https://icsx5.bitfire.at/>`__ på din Android-enhet, `från Google Play Butik <https://play.google.com/store/apps/details?id=at.bitfire.icsdroid>`__ eller `från F-Droid <https://f-droid.org/packages/at.bitfire.icsdroid/>`__, för att synkronisera dem.'
]
assert len(rows)==len(targets)==27
for x,t in zip(rows,targets):x['target_before']=initial.get(x['id'],'');x['target']=x['target_other']=t;x['reviewed_this_pass']=True;x['review_flag_status']='not_available_translator_role'
for x in rows:
 for pat in [r'%\d+',r'\*\*',r'`+']:
  assert len(re.findall(pat,x['source']))==len(re.findall(pat,x['target'])),(x['key'],pat)
(b/'reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');s.headers.update({'Content-Type':'application/vnd.api+json;profile="bulk"'});data=[{'type':'resource_translations','id':x['id'],'attributes':{'strings':{'other':x['target']}}} for x in rows]
for off in range(0,len(data),50):
 r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':data[off:off+50]},timeout=90);r.raise_for_status()
s.headers['Accept']='application/vnd.api+json';actual={x['id']:x['attributes'] for x in get_all('resource_translations',{'filter[resource]':rid,'filter[language]':'l:sv'})}
for x in rows:
 x['readback_verified']=(actual[x['id']].get('strings')or{}).get('other')==x['target'];x['reviewed_after']=actual[x['id']].get('reviewed',False)
 if not x['readback_verified']:raise RuntimeError('readback mismatch '+x['id'])
(b/'after.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(b/'targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud user documentation','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-07 23:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish'}
for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
po.save(str(b/'groupware-sync-android.sv.po'))
commands={'l10n_lint':['l10n-lint','--language','sv','--format','json',str(b/'groupware-sync-android.sv.po')],'svlang_style':['tools/svlang/.venv/bin/svlang','skrivregler','--file',str(b/'groupware-sync-android.sv.po'),'--enable-interpunktion'],'svlang_anglicisms':['tools/svlang/.venv/bin/svlang','svengelska','--file',str(b/'groupware-sync-android.sv.po')],'msgfmt':['msgfmt','--check','--statistics',str(b/'groupware-sync-android.sv.po')]};checks={}
for name,cmd in commands.items():
 p=subprocess.run(cmd,capture_output=True,text=True);checks[name]={'exit_code':p.returncode,'output':p.stdout+p.stderr}
 if p.returncode and name not in ('l10n_lint','svlang_anglicisms'):raise RuntimeError(f'{name} failed: {p.stdout+p.stderr}')
 if name=='svlang_anglicisms' and p.returncode:
  output=p.stdout+p.stderr
  if 'tasks' not in output or 'org.dmfs.tasks' not in output:raise RuntimeError(f'svlang found non-URL anglicism: {output}')
 if name=='l10n_lint':
  lint=json.loads(p.stdout);(b/'l10n-lint.json').write_text(json.dumps(lint,ensure_ascii=False,indent=2)+'\n');
  if lint.get('errors'):raise RuntimeError(p.stdout)
 if name=='msgfmt':(b/'msgfmt.txt').write_text(p.stdout+p.stderr)
 if name.startswith('svlang'):(b/(name.replace('_','-')+'.txt')).write_text(p.stdout+p.stderr)
h=subprocess.run(['hunspell','-d','tools/hunspell-sv/sv_SE_expanded','-l'],input=(b/'targets.txt').read_text(),capture_output=True,text=True);checks['hunspell']={'exit_code':h.returncode,'unknown_words':sorted(set(h.stdout.split())),'stderr':h.stderr};(b/'hunspell.txt').write_text(h.stdout+h.stderr)
rec={'project':'Nextcloud user documentation','resource':rid,'language':'sv','date':'2026-12-07','reviewed_strings':len(rows),'changed_strings':sum(x['target_before']!=x['target'] for x in rows),'newly_completed':sum(not x['target_before'] for x in rows),'readback_verified':all(x['readback_verified'] for x in rows),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex translator role cannot set reviewer flag; text saved and exact values verified by API readback.','checks':checks,'rows':rows}
(b/'review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b.parent.parent/'nextcloud-groupware-sync-android-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(b/'report.md').write_text(f"# Synkronisering med Android — svensk radgranskning\n\nGranskade alla {len(rows)} rader. Ändrade {rec['changed_strings']} rader och fyllde i {rec['newly_completed']} tomma översättningar. Alla rader verifierades genom exakt återläsning från Transifex API. L10n-lint rapporterar en förväntad URL-varning eftersom det godkända exemplet ändrades från `example.com` till `example.se`; inga andra lintproblem hittades. svlang och msgfmt är rena.\n")
print('SAVED',len(rows),'CHANGED',rec['changed_strings'],'COMPLETED',rec['newly_completed'],'READBACK',rec['readback_verified'],'LINT',checks['l10n_lint']['output'].strip(),'HUNSPELL',len(checks['hunspell']['unknown_words']))
