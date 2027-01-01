from pathlib import Path
import difflib,json,polib
s=Path('source.cpp').read_text()
# Locate the actual C++ string literal, retaining its exact escaping.
lines=s.splitlines(keepends=True)
indices=[i for i,l in enumerate(lines) if 'stop(' in l and 'must be a named list keyed by dataset title' in l]
assert len(indices)==1
i=indices[0]
source='`datasets` must be a named list keyed by dataset title (e.g. list(Iris = iris)): the dataset selection option(s) %1$s select a title matching none of: %2$s'
target='`datasets` måste vara en namngiven lista med datamängdernas titlar som nycklar (t.ex. list(Iris = iris)). Alternativen %1$s väljer ingen av titlarna: %2$s'
r='stop(gettextf('+json.dumps(source)+', paste(selectionOptions, collapse = ", "), paste(names(datasets), collapse = ", ")), domain = NA)'
prefix=lines[i].split('+ "',1)[0]
lines[i]=prefix+'+ '+json.dumps(r+'\n',ensure_ascii=False)+'\n'
new=''.join(lines)
Path('source-proposed.cpp').write_text(new)
diff=difflib.unified_diff(s.splitlines(keepends=True),new.splitlines(keepends=True),fromfile='a/QMLComponents/rsyntax/rsyntax.cpp',tofile='b/QMLComponents/rsyntax/rsyntax.cpp')
Path('proposed.patch').write_text(''.join(diff))
p=polib.POFile()
p.metadata={'Project-Id-Version':'JASP Desktop dataset diagnostic proposal','Language':'sv','PO-Revision-Date':'2027-01-01 00:00+0100','Last-Translator':'Swedish localization','Language-Team':'Swedish','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
p.append(polib.POEntry(msgid=source,msgstr=target,flags=['c-format']))
p.save('catalog.po')
Path('text.txt').write_text(target+'\n')
# Save the emitted R expression for the execution check.
Path('emitted.R').write_text(r+'\n')
