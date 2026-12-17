#!/usr/bin/env python3
"""Build reproducible PO/API review artifacts for the 41 untranslated strings."""
import json, re
from pathlib import Path
import polib

P = Path(__file__).parent
snapshot = json.loads((P/'component-preflight-and-missing.json').read_text())
review = json.loads((P/'reviewed-translations.json').read_text())
sources = {int(x['id']): x for x in snapshot['missingStrings']}
assert len(sources) == 41 and len(review) == 41
assert set(sources) == {x['stringId'] for x in review}
tokens = re.compile(r'%\{[^}]+\}|%\d*\$?[sdif]|%[sdif]')
markup = re.compile(r'</?[A-Za-z][^>]*>|\*\*|__|`')
api_payload=[]
pot=polib.POFile();pot.metadata={'Project-Id-Version':'GitLab','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'n/a','Language-Team':'n/a','Language':'en','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
po=polib.POFile();po.metadata={'Project-Id-Version':'GitLab','PO-Revision-Date':'2026-12-17 15:10+0100','Last-Translator':'Swedish translation team','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}

def forms(src):
    return src if isinstance(src,dict) else {'other':src}
def prefix(text):
    return text.split('|',1)[0]+'|' if '|' in text else ''
def strip_prefix(text, pre):
    return text[len(pre):] if pre and text.startswith(pre) else text

for item in review:
    sid=item['stringId']; srcrow=sources[sid]; srcforms=forms(srcrow['text'])
    trforms=item.get('plural',{'other':item.get('translation')})
    assert set(srcforms)==set(trforms), (sid,set(srcforms),set(trforms))
    src_values=list(srcforms.values()); target_values=list(trforms.values())
    for form,source in srcforms.items():
        target=trforms[form]
        pre=prefix(source)
        if pre:
            assert source.startswith(pre) and '|' in source
        assert target and target.strip()==target, (sid,form,'blank or edge whitespace')
        src_body=strip_prefix(source,pre); trg_body=target
        assert not prefix(target), (sid,'review text unexpectedly contains a context prefix')
        assert sorted(tokens.findall(src_body))==sorted(tokens.findall(trg_body)), (sid,form,'placeholder mismatch',tokens.findall(src_body),tokens.findall(trg_body))
        assert sorted(markup.findall(src_body))==sorted(markup.findall(trg_body)), (sid,form,'markup mismatch')
        assert src_body.count('\n')==trg_body.count('\n'), (sid,form,'line break count mismatch')
        assert src_body.count('&')==trg_body.count('&'), (sid,form,'accelerator/ampersand mismatch')
        # Literal identifiers and URL-like examples are code-dependent.
        for technical in re.findall(r'(?<![\w])(?:organization_id|X-GitLab-Organization-ID|HTTP\(S\)|Git|OAuth|Artifact Central)(?![\w])',src_body):
            assert technical in trg_body, (sid,'technical token lost',technical)
        for marker in re.findall(r'!%\{[^}]+\}|#%\{[^}]+\}|:warning:|\b123\b',src_body):
            assert marker in trg_body, (sid,'visible technical/example marker lost',marker)
        api_payload.append({'stringId':sid,'languageId':'sv-SE','text':pre+target,'pluralCategoryName':form,'addToTm':False} if isinstance(srcrow['text'],dict) else {'stringId':sid,'languageId':'sv-SE','text':pre+target,'addToTm':False})
    src_plural=isinstance(srcrow['text'],dict)
    if src_plural:
        one=next(iter(srcforms.values())); other=list(srcforms.values())[-1]
        entry=polib.POEntry(msgid=one,msgid_plural=other,msgstr_plural={0:strip_prefix(trforms['one'],prefix(one)),1:strip_prefix(trforms['other'],prefix(other))},occurrences=[('locale/gitlab.pot',str(sid))])
        pot.append(polib.POEntry(msgid=one,msgid_plural=other,msgstr_plural={0:'',1:''},occurrences=[('locale/gitlab.pot',str(sid))]))
    else:
        source=srcforms['other']; translated=trforms['other']; pre=prefix(source)
        entry=polib.POEntry(msgid=source,msgstr=strip_prefix(translated,pre),occurrences=[('locale/gitlab.pot',str(sid))])
        pot.append(polib.POEntry(msgid=source,occurrences=[('locale/gitlab.pot',str(sid))]))
    po.append(entry)

(P/'upload-payload.json').write_text(json.dumps(api_payload,ensure_ascii=False,indent=2)+'\n')
pot.save(P/'missing-strings-reference.pot')
po.save(P/'reviewed-delta.po')
print(json.dumps({'entries':len(review),'apiForms':len(api_payload),'sourcePluralEntries':sum(isinstance(sources[x['stringId']]['text'],dict) for x in review),'placeholderMarkupTechnicalChecks':'passed','pot':str(P/'missing-strings-reference.pot'),'po':str(P/'reviewed-delta.po')},ensure_ascii=False,indent=2))
