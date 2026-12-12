import json,html
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent
rows=json.loads((D/'twofactor_totp-source.json').read_text())
tr={
'Your secret is {secret}. Enter it manually, or scan the QR code with an authenticator app.':'Din hemlighet är {secret}. Ange den manuellt eller skanna QR-koden med en autentiseringsapp.',
'Could not disable TOTP':'Det gick inte att inaktivera TOTP',
'Authenticator app':'Autentiseringsapp',
'Time-based one-time password (TOTP)':'Tidsbaserat engångslösenord (TOTP)',
'Set up authenticator app':'Konfigurera en autentiseringsapp',
'Verification code from app':'Verifieringskod från appen',
}
assert len(rows)==len(tr)==6 and {x['key'] for x in rows}==set(tr)
(D/'twofactor_totp-targets.json').write_text(json.dumps([{'id':x['id'],'source':x['key'],'target':tr[x['key']]} for x in rows],ensure_ascii=False,indent=2)+'\n')
# Complete PO package for reviewed new strings only
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud twofactor_totp\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
def q(s): return json.dumps(s,ensure_ascii=False)
for x in rows:
 po += [f'msgctxt {q("Transifex ID: "+x["id"])}',f'msgid {q(x["key"])}',f'msgstr {q(tr[x["key"]])}','']
(D/'twofactor_totp-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
# TMX 1.4
root=Element('tmx',version='1.4'); h=SubElement(root,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'}); body=SubElement(root,'body')
for x in rows:
 tu=SubElement(body,'tu',{'tuid':x['id']}); SubElement(tu,'tuv',{'xml:lang':'en'}).append(Element('seg')); tu[-1][0].text=x['key']; tuv=SubElement(tu,'tuv',{'xml:lang':'sv'}); seg=SubElement(tuv,'seg'); seg.text=tr[x['key']]
ElementTree(root).write(D/'twofactor_totp-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'twofactor_totp-targets.txt').write_text('\n'.join(x['id'] for x in rows)+'\n')
