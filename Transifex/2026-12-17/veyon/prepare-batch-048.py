import json
from pathlib import Path
P=Path(__file__).parent
rows=json.loads((P/'remaining-admin-first20.json').read_text())
fixes={
'o:veyon-solutions:p:veyon:r:admin-manual:s:c554626c0e76a3b74ec0ed2a3dbdcacb':'Veyon 4.1 var den första funktionsversionen i Veyon 4-serien. Även om förändringen inte märks för slutanvändaren var den viktigaste nyheten att plattformsstödet modulariserades: alla plattformsspecifika funktioner flyttades till separata insticksmoduler. Det förbättrade stödet för respektive plattform avsevärt och gör det enklare att lägga till stöd för fler plattformar framöver. Dessutom innehåller Veyon 4.1 många förbättringar och nya funktioner jämfört med 4.0:',
'o:veyon-solutions:p:veyon:r:admin-manual:s:3aa7f4681ac3fac56778bde177633d63':'Plattformsspecifik kod har flyttats till insticksmoduler för respektive plattform.',
'o:veyon-solutions:p:veyon:r:admin-manual:s:52b49fe3e43a92a60db52e6b2c9809d8':'Datorer kan nu ordnas genom att dra och släppa dem.',
'o:veyon-solutions:p:veyon:r:admin-manual:s:700749713c48db0a3609b2eb323bcd7d':'Uppdateringsintervall, bakgrundsfärg och bildtext för miniatyrbilden kan nu ställas in.',
'o:veyon-solutions:p:veyon:r:admin-manual:s:a70c2c729c1bd8c547862ac78c3230e1':'Hanteringen av autentiseringsnycklar i både Configurator och kommandoraden har setts över helt.',
}
notes={
'``Master/ConfirmUnsafeActions``':'Produktens konfigurationsnyckel; kodliteral ska stå oförändrad.',
'``LDAP/UserLoginAttribute``':'LDAP-konfigurationsnyckel; kodliteral ska stå oförändrad.',
'``LDAP/UserLoginNameAttribute``':'LDAP-konfigurationsnyckel; kodliteral ska stå oförändrad.',
'``LDAP/ComputerRoomMembersByAttribute``':'LDAP-konfigurationsnyckel; kodliteral ska stå oförändrad.',
'``LDAP/ComputerLocationsByAttribute``':'LDAP-konfigurationsnyckel; kodliteral ska stå oförändrad.',
'``LDAP/ComputerRoomMembersByContainer``':'LDAP-konfigurationsnyckel; kodliteral ska stå oförändrad.',
'``LDAP/ComputerLocationsByContainer``':'LDAP-konfigurationsnyckel; kodliteral ska stå oförändrad.',
'``LDAP/ComputerRoomAttribute``':'LDAP-konfigurationsnyckel; kodliteral ska stå oförändrad.',
'``LDAP/ComputerLocationAttribute``':'LDAP-konfigurationsnyckel; kodliteral ska stå oförändrad.',
'``LDAP/ComputerRoomNameAttribute``':'LDAP-konfigurationsnyckel; kodliteral ska stå oförändrad.',
'``LDAP/LocationNameAttribute``':'LDAP-konfigurationsnyckel; kodliteral ska stå oförändrad.',
'Veyon 4.1':'Versionsbeteckning; oförändrad.',
'All passwords in configuration are now encrypted.':'Befintlig översättning är korrekt och idiomatisk.',
'Platform-specific code has been moved into platform plugins.':'Rättar engelsk term till etablerat svenskt insticksmodul och uttrycker plattformsrelationen naturligt.',
'Computers can now be arranged via drag and drop.':'Ersätter direktöversättningen ”arrangeras via dra och släpp” med idiomatisk svensk interaktionsbeskrivning.',
'A button for hiding powered off computers has been added.':'Befintlig översättning återger funktionen korrekt.',
'Refresh interval, background color and thumbnail caption are now configurable.':'Gör uppräkningen tydligare och ersätter ”konfigurerbara” med naturligt ”kan ställas in”.',
'Authentication key management for both Configurator and command line has been revised completely.':'Ersätter ”reviderats” med idiomatiskt ”setts över” och förtydligar att hanteringen finns i båda gränssnitten.',
'Computers and rooms can now be managed at the command line.':'Befintlig översättning är korrekt.',
}
out=[]
for i,r in enumerate(rows,1):
 src=r['source_forms'].get('other','');old=r['target_forms'].get('other','');tid=r['translation_id'];sid=r['resource_string_id']
 if not tid:raise ValueError(f'Missing translation object {sid}')
 new=fixes.get(sid,old)
 entry={'row':2429+i,'resource_row':1300+i,'resource':r['resource'],'resource_string_id':sid,'translation_id':tid,'source':r['source_forms'],'old':r['target_forms'],'target':new,'changed':new!=old,'basis':notes.get(src,'Manuell radgranskning av källa, måltext, tekniska detaljer, grammatik och terminologi.'),'row_by_row_reviewed':True}
 out.append(entry)
(P/'review-batch-048.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
Path(P/'reviewed-048-input.txt').write_text('\n'.join(x['target'] for x in out)+'\n',encoding='utf-8')
print('reviewed',len(out),'changed',sum(x['changed'] for x in out))
