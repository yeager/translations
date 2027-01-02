import requests,json,pathlib
root=pathlib.Path(__file__).parent
base='https://raw.githubusercontent.com/openclaw/openclaw/'
path='/ui/src/i18n/.i18n/sv.tm.jsonl'
refs=['a17cdcb734bae225733d59c95eb81e44c12207cd','b5393f918e93674cb253b9b5edeafe69ebe5ddbd','88c7df8d816a02f968ebe22e9a12f1b6e166e4a2']
texts=[]
for ref in refs:
    r=requests.get(base+ref+path,timeout=60);r.raise_for_status();texts.append(r.text.splitlines())
maps=[{v[0]:v for line in lines[1:] if (v:=json.loads(line))} for lines in texts]
a,b,c=maps
delta={k for k in a if k in b and a[k][2]!=b[k][2]}
assert all(k in c and c[k][1]==b[k][1] and c[k][2] in (a[k][2],b[k][2]) for k in delta)
changes=[]
out=[texts[2][0]]
for line in texts[2][1:]:
    row=json.loads(line);k=row[0]
    if k in delta:
        changes.append(dict(key=k,source=row[1],before=row[2],after=b[k][2]))
        row[2:]=b[k][2:]
        line=json.dumps(row,ensure_ascii=False,separators=(',',':'))
    out.append(line)
(root/'sv.tm.jsonl').write_text('\n'.join(out)+'\n')
(root/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
(root/'refs.json').write_text(json.dumps(dict(old_base=refs[0],old_head=refs[1],new_base=refs[2],changes=len(changes)),indent=2))
print('Reapplied',len(changes),'source-matched translations')
