import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent;rows=json.loads((D/'twofactor_gateway-source.json').read_text())
tr={
'Only administrators can delete the last instance of a gateway, because it removes the gateway for all users.':'Endast administratörer kan ta bort den sista instansen av en gateway, eftersom det tar bort gatewayen för alla användare.',
'This is the last instance of the gateway. Deleting it removes the gateway for all users who set it up.':'Det här är den sista instansen av gatewayen. Om den tas bort försvinner gatewayen för alla användare som har konfigurerat den.',
'Removing the gateway failed. Nothing or only part of it was removed; check the log, then run "occ twofactorauth:gateway:remove %s".':'Det gick inte att ta bort gatewayen helt. Inget eller bara en del togs bort. Kontrollera loggen och kör sedan "occ twofactorauth:gateway:remove %s".',
'File locking must be enabled to change gateways.':'Fillåsning måste vara aktiverad för att ändra gateways.',
'The gateway configuration changed. Please try again.':'Konfigurationen för gatewayen har ändrats. Försök igen.',
'Another change to this gateway is running. Please try again.':'En annan ändring av gatewayen pågår. Försök igen.',
'`%1$s` is your Nextcloud authentication code for %2$s':'`%1$s` är din autentiseringskod för Nextcloud-instansen %2$s',
'%1$s is your Nextcloud authentication code for %2$s':'%1$s är din autentiseringskod för Nextcloud-instansen %2$s',
'This gateway is not available for your account':'Den här gatewayen är inte tillgänglig för ditt konto',
'The gateway configuration is temporarily unavailable. Please try again.':'Konfigurationen för gatewayen är tillfälligt otillgänglig. Försök igen.',
'This gateway is not configured':'Den här gatewayen är inte konfigurerad',
'Invalid gateway':'Ogiltig gateway',
'It is the last instance of this gateway: all users who set up this gateway lose it as a second factor.':'Det här är den sista instansen av gatewayen: alla användare som har konfigurerat tjänsten förlorar den som andra faktor.',
'The instance could not be deleted.':'Det gick inte att ta bort instansen.',
}
assert len(rows)==len(tr)==14 and {x['source'] for x in rows}==set(tr)
targets=[{'id':x['id'],'key_id':x['key_id'],'source':x['source'],'target':tr[x['source']]} for x in rows]
(D/'twofactor_gateway-targets.json').write_text(json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Two-Factor Gateway\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in targets:po += [f'msgctxt {q("Transifex ID: "+x["id"])}',f'msgid {q(x["source"])}',f'msgstr {q(x["target"])}','']
(D/'twofactor_gateway-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
tmx=Element('tmx',version='1.4');SubElement(tmx,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(tmx,'body')
for x in targets:
 tu=SubElement(body,'tu',{'tuid':x['id']});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source'];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=x['target']
ElementTree(tmx).write(D/'twofactor_gateway-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'twofactor_gateway-targets.txt').write_text('\n'.join(x['id'] for x in targets)+'\n');print('Prepared',len(targets),'targets')
