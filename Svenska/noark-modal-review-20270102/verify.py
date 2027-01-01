import re,polib,json,collections
from pathlib import Path
p=Path(__file__).parent
po=polib.pofile(str(p/'baseline.po'))
def has(pattern,s):return bool(re.search(pattern,s,re.I))
def count(a,b,exclude=None):
 return sum(bool(e.msgstr) and has(a,e.msgid) and (not has(b,e.msgstr)) and not (exclude and has(exclude,e.msgid)) for e in po)
report={
 'entries':len(po),
 'potential_missing_mandatory_word':count(r'\b(?:skal|må)\b',r'\b(?:ska|skall|måste|kräver|skyldig\w*)\b',r'\b(?:bør|burde)\b'),
 'potential_missing_kan_ikke':count(r'\bkan ikke\b',r'\bkan (?:inte|ej|icke)\b'),
 'potential_missing_skal_ikke':count(r'\bskal ikke\b',r'\b(?:ska|skall|får) (?:inte|ej|icke)\b'),
 'markup_count_differences':sum(collections.Counter(re.findall(r'</?([a-z][\w.-]*)(?:\s[^<>]*)?>',e.msgid))!=collections.Counter(re.findall(r'</?([a-z][\w.-]*)(?:\s[^<>]*)?>',e.msgstr)) for e in po if e.msgstr)
}
(p/'report.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
