import collections,json,re,pathlib
root=pathlib.Path(__file__).parent
rows=json.loads((root/'ledger.json').read_text())
patterns={
 'printf':r'%(?:\d+\$)?[-+#0]*\d*(?:\.\d+)?(?:hh|ll|[hlLjzt])?[diouxXeEfFgGcrsa]',
 'qt':r'%\d+\b',
 'braces':r'\{[^{}]*\}',
 'html':r'</?[A-Za-z][^<>]*?>',
}
report={}
for name,pattern in patterns.items():
 mismatches=[]
 for row in rows:
  source=collections.Counter(re.findall(pattern,row['source']))
  target=collections.Counter(re.findall(pattern,row['target']))
  if source!=target:mismatches.append({'source':row['source'],'target':row['target'],'missing':list((source-target).elements()),'extra':list((target-source).elements())})
 report[name]=mismatches
(root/'structured-tokens.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print({k:len(v) for k,v in report.items()})
