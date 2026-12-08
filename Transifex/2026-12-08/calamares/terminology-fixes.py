import json,time,requests,concurrent.futures
from pathlib import Path
D=Path(__file__).parent;rows=json.load(open(D/'before.json'))
fix={
'No partitions are defined.':'Inga partitioner har angetts.',
'Set timezone to %1.':'Ställer in tidszonen på %1.',
'Cannot chmod sudoers file.':'Det gick inte att ändra behörigheterna för sudoers-filen.',
'Cannot create sudoers file for writing.':'Det gick inte att skapa en sudoers-fil för skrivning.',
'rootMountPoint is %1':'Monteringspunkten för rotpartitionen är %1.',
'Boot':'Start',
'Boot partition not encrypted':'Startpartitionen är inte krypterad',
'Root':'Rot',
'Swap':'Växlingsutrymme',
'No swap':'Ingen växlingspartition',
'Reuse swap':'Återanvänd växlingspartitionen',
'Swap (no Hibernate)':'Växlingsutrymme (utan viloläge)',
'Swap (with Hibernate)':'Växlingsutrymme (med viloläge)',
'Successfully disabled swap %1.':'Växlingsutrymmet %1 har inaktiverats.',
'Successfully cleared swap %1.':'Växlingsutrymmet %1 har rensats.',
'Configuring encrypted swap.':'Konfigurerar krypterat växlingsutrymme.',
'Create a swap file.':'Skapa en växlingsfil.',
'codec':'kodek',
'Gaming':'Spel',
'Master Boot Record of %1':'Huvudstartsektorn för %1',
'Master Boot Record (MBR)':'Huvudstartsektor (MBR)',
'Encrypted rootfs setup error':'Fel vid konfiguration av krypterat rotfilsystem',
'Root partition %1 is LUKS but no passphrase has been set.':'Rotpartitionen %1 använder LUKS, men ingen lösenfras har angetts.',
'Could not create LUKS key file for root partition %1.':'Det gick inte att skapa en LUKS-nyckelfil för rotpartitionen %1.',
'No root mount point is set for MachineId.':'Ingen monteringspunkt för rotpartitionen har angetts för MachineId.',
'Cannot disable root account.':'Det gick inte att inaktivera root-kontot.',
'root is not allowed as username.':'root får inte användas som användarnamn.',
'Reuse user password as root password':'Använd användarlösenordet även som root-lösenord',
'Choose a root password to keep your account safe.':'Välj ett root-lösenord för att skydda kontot.',
'Root password':'Root-lösenord',
'Repeat root password':'Upprepa root-lösenordet',
'This storage device has %1 on it. What would you like to do?<br/>You will be able to review and confirm your choices before any change is made to the storage device.':'Den här lagringsenheten innehåller %1. Vad vill du göra?<br/>Du kan granska och bekräfta dina val innan några ändringar görs på lagringsenheten.',
'This storage device already has an operating system on it. What would you like to do?<br/>You will be able to review and confirm your choices before any change is made to the storage device.':'Den här lagringsenheten innehåller redan ett operativsystem. Vad vill du göra?<br/>Du kan granska och bekräfta dina val innan några ändringar görs på lagringsenheten.',
'This storage device has multiple operating systems on it. What would you like to do?<br/>You will be able to review and confirm your choices before any change is made to the storage device.':'Den här lagringsenheten innehåller flera operativsystem. Vad vill du göra?<br/>Du kan granska och bekräfta dina val innan några ändringar görs på lagringsenheten.',
'<strong>Erase disk</strong><br/>This will <font color="red">delete</font> all data currently present on the selected storage device.':'<strong>Radera disken</strong><br/>Detta <font color="red">tar bort</font> alla data på den valda lagringsenheten.',
'This storage device has one of its partitions <strong>mounted</strong>.':'En av partitionerna på den här lagringsenheten är <strong>monterad</strong>.',
'An EFI system partition cannot be found anywhere on this system. Please go back and use manual partitioning to set up %1.':'Det gick inte att hitta någon EFI-systempartition. Gå tillbaka och använd manuell partitionering för att konfigurera %1.',
'This storage device already has an operating system on it, but the partition table <strong>%1</strong> is different from the needed <strong>%2</strong>.<br/>':'Den här lagringsenheten innehåller redan ett operativsystem, men partitionstabellen <strong>%1</strong> är inte den förväntade <strong>%2</strong>.<br/>',
'A separate boot partition was set up together with an encrypted root partition, but the boot partition is not encrypted.<br/><br/>There are security concerns with this kind of setup, because important system files are kept on an unencrypted partition.<br/>You may continue if you wish, but filesystem unlocking will happen later during system startup.<br/>To encrypt the boot partition, go back and recreate it, selecting <strong>Encrypt</strong> in the partition creation window.':'En separat startpartition har skapats tillsammans med en krypterad rotpartition, men startpartitionen är inte krypterad.<br/><br/>Det här medför säkerhetsrisker eftersom viktiga systemfiler lagras på en okrypterad partition.<br/>Du kan fortsätta om du vill, men filsystemet låses då upp senare vid systemstart.<br/>Om du vill kryptera startpartitionen går du tillbaka och skapar den på nytt. Välj <strong>Kryptera</strong> i dialogrutan för partitionsskapande.'}
updates=[]
for r in rows:
 if r['source'] in fix and r['translation']!=fix[r['source']]:updates.append({'id':r['id'],'resource':r['resource'],'source':r['source'],'target':fix[r['source']]})
print('updates',len(updates))
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def patch(x):
 u='https://rest.api.transifex.com/resource_translations/'+x['id'];d={'data':{'id':x['id'],'type':'resource_translations','attributes':{'strings':{'other':x['target']}}}}
 q=requests.patch(u,headers=H,json=d,timeout=60);q.raise_for_status()
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:list(ex.map(patch,updates))
# Paginated exact readback for all four project resources.
live={}
for rid in sorted(set(x['resource'] for x in rows)):
 u='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':rid,'filter[language]':'l:sv'}
 while u:
  q=requests.get(u,headers=H,params=params if u.endswith('resource_translations') else None,timeout=60);q.raise_for_status();d=q.json();live.update({x['id']:x['attributes'] for x in d['data']});u=d.get('links',{}).get('next');params=None
for x in updates:
 if live[x['id']]['strings'].get('other')!=x['target']:raise RuntimeError('readback mismatch '+x['id'])
ledger=json.load(open(D/'review-ledger.json'))
for x in ledger:
 x['translation_after']=live[x['id']]['strings'].get('other');x['changed']=x['translation_after']!=x['translation_before']
(D/'review-ledger.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(D/'terminology-fixes.json').write_text(json.dumps(updates,ensure_ascii=False,indent=2)+'\n')
(D/'terminology-fixes-readback.json').write_text(json.dumps([{'id':x['id'],'strings':live[x['id']]['strings']} for x in updates],ensure_ascii=False,indent=2)+'\n')
(D/'after.json').write_text(json.dumps([{'id':x['id'],'strings':live[x['id']]['strings'],'reviewed':live[x['id']].get('reviewed')} for x in rows],ensure_ascii=False,indent=2)+'\n')
import json as jj
with (D/'calamares-reviewed.sv.po').open('w') as f:
 f.write('msgid ""\nmsgstr ""\n"Language: sv\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n\n')
 for x in ledger:f.write('msgctxt '+jj.dumps(x['context'] or '',ensure_ascii=False)+'\nmsgid '+jj.dumps(x['source'],ensure_ascii=False)+'\nmsgstr '+jj.dumps(x['translation_after'] or '',ensure_ascii=False)+'\n\n')
(D/'targets-full.txt').write_text('\n'.join(x['translation_after'] or '' for x in ledger)+'\n')
print('verified',len(updates),'total changes',sum(x['changed'] for x in ledger))
