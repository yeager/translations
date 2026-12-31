import json,re,collections,pathlib
r=pathlib.Path(__file__).parent
rows=json.loads((r/'ledger.json').read_text())
issues=collections.defaultdict(list)
neg_en=re.compile(r'\b(?:not|cannot|never|unable|invalid|illegal|wrong|unsupported)\b',re.I)
neg_sv=re.compile(r'\b(?:inte|ej|aldrig|omöjlig\w*|ogiltig\w*|otillåten\w*|fel\w*|oförenlig\w*|sakna\w*|för få|otillräcklig\w*)\b',re.I)
for x in rows:
 s,t=x['source'],x['target']
 if not t:issues['empty'].append(x)
 if neg_en.search(s) and not neg_sv.search(t) and len(s)>20:
  issues['negation_review'].append(x)
 nums=lambda v:collections.Counter(re.findall(r'(?<![\w%])\d+(?!\w)',re.sub(r'%\d+|\{[^{}]*\}','',v)))
 if nums(s)!=nums(t):issues['numbers_review'].append(x)
 if re.search(r'\b(?:expected|cannot|failed|must|not)\b',t,re.I):issues['english_review'].append(x)
 if s.count('\n')!=t.count('\n'):issues['linebreak_review'].append(x)
(r/'semantic-candidates.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print({k:len(v) for k,v in issues.items()})
