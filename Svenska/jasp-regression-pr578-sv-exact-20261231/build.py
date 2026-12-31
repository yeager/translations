import collections,json,re,polib
from pathlib import Path
src=polib.pofile('source.pot')
union=polib.pofile('union.po')
old=polib.pofile('base.pot')
tr={e.msgid:e for e in union}
assert len(tr)==len(union)
out=polib.POFile()
out.metadata={'Project-Id-Version':'jaspRegression PR 578','Language':'sv',
 'PO-Revision-Date':'2026-12-31 00:00+0000','Last-Translator':'Swedish review draft',
 'Language-Team':'Swedish','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit',
 'Plural-Forms':'nplurals=2; plural=(n != 1);'}
for e in src:
 t=tr[e.msgid]
 assert e.msgid_plural==t.msgid_plural,(e.msgid,e.msgid_plural,t.msgid_plural)
 n=polib.POEntry(msgid=e.msgid,msgid_plural=e.msgid_plural,
                 msgstr=t.msgstr,msgstr_plural=dict(t.msgstr_plural),flags=t.flags[:])
 assert n.msgstr or n.msgstr_plural
 out.append(n)
out.save('catalog.po')
a={e.msgid for e in src};b={e.msgid for e in union};c={e.msgid for e in old}
report={'source_revision':'c8222935821e01c83ac9ae1b673496eafbb0916d',
 'jasp_actions_revision':'7abda29a4c11af777d0ade91213ae2fc0680fd18',
 'source_entries':len(a),'plural_pairs':sum(bool(e.msgid_plural) for e in src),
 'new':sorted(a-c),'removed_since_base':sorted(c-a),'excluded_union':sorted(b-a)}
Path('source-diff.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
Path('text.txt').write_text('\n'.join(e.msgstr or ' '.join(e.msgstr_plural.values()) for e in out)+'\n')
print('Exact',len(a),'plural',report['plural_pairs'],'new',len(a-c),'removed',len(c-a))
