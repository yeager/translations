import json, re, copy, collections
from pathlib import Path
P=Path(__file__).parent
rows=json.load(open(P/'preupload-current-0026.json'))
delta=json.load(open(P/'delta-0026.json'))
work=json.load(open(P/'sv-working-after-0025.json'))
assert len(rows)==len(delta)==100
assert len({r['context'] for r in rows})==100
assert all(r['target']==[''] and not r['fuzzy'] for r in rows)
assert {r['context'] for r in rows}==set(delta)
# Existing local catalog is the current Weblate export plus prior reviewed additions.
for row in rows:
    key=row['context']; source=row['source'][0]; target=delta[key]
    # Compare visible ICU and runtime interpolation names, selector syntax, markup, line breaks,
    # trailing whitespace and printf placeholders. ICU plural '#' is checked by count too.
    vars_re=r'(?<!\\)%[-+#0-9.]*[a-zA-Z]|<[^>]+>|(?<!\\)#'
    def sig(s):
        return (re.findall(vars_re,s),s.count('\n'),s.endswith(' '),collections.Counter(re.findall(r'<[^>]+>',s)))
    assert sig(source)==sig(target),(key,sig(source),sig(target))
    # More exact ICU placeholder names/selectors guard.
    assert re.findall(r'\{([A-Za-z_][A-Za-z0-9_]*)(?=\s*(?:,|\}))',source)==re.findall(r'\{([A-Za-z_][A-Za-z0-9_]*)(?=\s*(?:,|\}))',target),key
    assert re.findall(r'\b(?:one|other|zero|two|few|many)\s*\{',source)==re.findall(r'\b(?:one|other|zero|two|few|many)\s*\{',target),key
    assert source.count('#')==target.count('#'),key
    # nested context update
    parts=key.split('.')
    obj=work
    for part in parts[:-1]: obj=obj[part]
    assert obj[parts[-1]]=='', (key,obj.get(parts[-1]))
    obj[parts[-1]]=target
json.dump(delta,open(P/'reviewed-delta-0026.json','w'),ensure_ascii=False,indent=2)
json.dump(work,open(P/'sv-working-after-0026.json','w'),ensure_ascii=False,indent=2)
json.dump({'batch':26,'strings':len(delta),'all_contexts_current_and_empty':True,'source_target_structure_checks':'passed','updated_values':len(delta)},open(P/'structure-0026.json','w'),ensure_ascii=False,indent=2)
print('PASS: 100 contexts current, empty and unique; ICU vars/selectors/#, markup, linebreaks, trailing spaces preserved; working catalog updated')
