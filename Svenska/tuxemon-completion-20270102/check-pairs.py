import polib,pathlib,json,re,collections
o=pathlib.Path(__file__).parent
rows=json.loads((o/'changes.json').read_text());p=polib.POFile()
p.metadata={'Project-Id-Version':'Tuxemon','PO-Revision-Date':'2027-01-02 00:00+0000','Last-Translator':'Swedish localization','Language-Team':'Swedish','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Language':'sv'}
for r in rows:
 p.append(polib.POEntry(msgctxt=r['id'],msgid=r['source'],msgstr=r['target']))
 assert collections.Counter(re.findall(r'\{[^{}]+\}',r['source']))==collections.Counter(re.findall(r'\{[^{}]+\}',r['target']))
p.save(str(o/'source-pairs.po'))
