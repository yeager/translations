from pathlib import Path
import collections,json,re,polib
r=Path(__file__).resolve().parent
def flat(d,p=()):
    if isinstance(d,dict):
        for k,v in d.items():yield from flat(v,p+(k,))
    elif isinstance(d,str):yield '.'.join(p),d
paths={'web':'apps/web/lib/i18n/locales/sv/translation.json','mobile':'apps/mobile/lib/i18n/locales/sv.json'}
pattern=re.compile(r'\{\{[^}]+\}\}|</?[A-Za-z][A-Za-z0-9]*(?:\s[^<>]*)?\s*/?>')
p=polib.POFile();p.metadata={'MIME-Version':'1.0','Content-Transfer-Encoding':'8bit','Content-Type':'text/plain; charset=UTF-8','Language':'sv','Project-Id-Version':'Karakeep','PO-Revision-Date':'2026-12-31 00:00+0000','Last-Translator':'AI-assisted review','Language-Team':'Swedish'}
issues=[]
for area,path in paths.items():
    en=dict(flat(json.loads((r.parent/'karakeep-live-followup-20261231/inputs'/f'{area}-en.json').read_text())))
    sv=dict(flat(json.loads((r/'proposed'/path).read_text())))
    assert en.keys()==sv.keys()
    for k,v in en.items():
        if not sv[k] or collections.Counter(pattern.findall(v))!=collections.Counter(pattern.findall(sv[k])):issues.append([area,k])
        if v:p.append(polib.POEntry(msgctxt=area+'.'+k,msgid=v,msgstr=sv[k]))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(e.msgstr for e in p))
print('Checked',len(p),'issues',issues)
raise SystemExit(bool(issues))
