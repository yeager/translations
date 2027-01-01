from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
fixes={
'type="attribute"':'type="attribute"',
'Means that the found string is the value of a translatable attribute. The entry "attribute" has the name of the attribute.':
'Det betyder att den hittade strängen är värdet för ett översättningsbart attribut. Posten "attribute" innehåller attributets namn.',
'The found string is the content of a translatable tag. The entry "tag_options" contains the option characters in front of the tag hierarchy in the module "tags" option.':
'Den hittade strängen är innehållet i en översättningsbar tagg. Posten "tag_options" innehåller alternativtecknen framför tagghierarkin i modulens alternativ "tags".',
"Note: In this case you don't have to specify which parameters are translatable, but po4a must know the type and number of parameters.":
'Observera att du i detta fall inte behöver ange vilka parametrar som är översättningsbara, men po4a måste känna till parametrarnas typ och antal.',
'This class is the ancestor of every po4a parser used to parse a document, to search translatable strings, to extract them to a PO file and to replace them by their translation in the output document.':
'Den här klassen är basklass för alla parsrar i po4a som analyserar ett dokument, söker efter översättningsbara strängar, extraherar dem till en PO-fil och ersätter dem med översättningarna i utdatadokumentet.',
}
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in po:
 if e.obsolete or e.fuzzy or e.msgid not in fixes:continue
 new=fixes[e.msgid]
 assert new!=e.msgstr
 changes.append(dict(context=e.msgctxt,source=e.msgid,before=e.msgstr,after=new))
 e.msgstr=new;focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=new))
assert len(changes)==len(fixes)
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Prepared',len(changes))
