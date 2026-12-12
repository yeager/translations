import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent;rows=json.loads((D/'client-source.json').read_text())
tr={
'Are you sure you want to leave the share %1?':'Är du säker på att du vill lämna delningen %1?',
'Leave share':'Lämna delning',
'Global exclusion list for all accounts and synchronized folders':'Global undantagslista för alla konton och synkroniserade mappar',
'Folder Ignore Settings':'Inställningar för ignorerade mappar',
'These patterns apply to “%1”. <a href="%2">Global exclusion settings</a> also apply.':'De här mönstren gäller för ”%1”. Även de <a href="%2">globala undantagsinställningarna</a> gäller.',
'Files or folders matching a pattern will not be synchronized.\n\nEnd a pattern with / to match folders only. For example, Cache/ ignores every folder named Cache at any depth, including its contents.\n\nItems where deletion is allowed will be deleted if they prevent a directory from being removed. This is useful for meta data.':'Filer eller mappar som matchar ett mönster synkroniseras inte.\n\nAvsluta ett mönster med / för att endast matcha mappar. Exempel: Cache/ ignorerar alla mappar som heter Cache, oavsett nivå, och deras innehåll.\n\nObjekt som får tas bort tas bort om de hindrar en katalog från att tas bort. Det är användbart för metadata.',
}
assert len(rows)==len(tr)==6 and {x['source'] for x in rows}==set(tr)
(D/'client-targets.json').write_text(json.dumps([{'id':x['id'],'source':x['source'],'target':tr[x['source']]} for x in rows],ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Desktop Client\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in rows:po += [f'msgctxt {q("Transifex ID: "+x["id"])}',f'msgid {q(x["source"])}',f'msgstr {q(tr[x["source"]])}','']
(D/'client-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
root=Element('tmx',version='1.4');SubElement(root,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(root,'body')
for x in rows:
 tu=SubElement(body,'tu',{'tuid':x['id']});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source'];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=tr[x['source']]
ElementTree(root).write(D/'client-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'client-targets.txt').write_text('\n'.join(x['id'] for x in rows)+'\n')
