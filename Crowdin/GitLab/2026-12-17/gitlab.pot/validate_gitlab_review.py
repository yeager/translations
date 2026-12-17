#!/usr/bin/env python3
"""Run independent language, spelling, and TBX checks on the GitLab delta."""
import json, re, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
P=Path(__file__).parent
review=json.loads((P/'reviewed-translations.json').read_text())
snapshot=json.loads((P/'component-preflight-and-missing.json').read_text())
sources={x['id']:x for x in snapshot['missingStrings']}
spell=[]
for x in review:
    values=x.get('plural',{}).values() if 'plural' in x else [x['translation']]
    spell.extend(re.sub(r'%\{[^}]+\}|:warning:', '', v) for v in values)
(P/'hunspell-input.txt').write_text('\n'.join(spell)+'\n')
(P/'svlang-input.txt').write_text('\n'.join(spell)+'\n')

def run(cmd, outfile):
    r=subprocess.run(cmd,capture_output=True,text=True)
    (P/outfile).write_text(r.stdout + (('\nSTDERR:\n'+r.stderr) if r.stderr else ''))
    return r

msgfmt=run(['msgfmt','--check','--check-format','-o','/dev/null',str(P/'reviewed-delta.po')],'msgfmt.log')
potfmt=run(['msgfmt','--check','--check-format','-o','/dev/null',str(P/'missing-strings-reference.pot')],'pot-msgfmt.log')
lint=run(['l10n-lint','--language','sv','--format','json',str(P/'reviewed-delta.po')],'l10n-lint.json')
spellcheck=run(['hunspell','-d','sv_SE','-p',str(P/'spelling-exceptions.pws'),'-l',str(P/'hunspell-input.txt')],'hunspell-unknown.txt')
sv=run(['svlang','check','--file',str(P/'svlang-input.txt')],'svlang-check.txt')
writing=run(['svlang','skrivregler','--file',str(P/'svlang-input.txt')],'svlang-writing-rules.txt')
root=ET.parse(P/'gitlab-terms.tbx').getroot(); terms=[]
for te in root.iter('termEntry'):
    en=svterm=None
    for ls in te.findall('langSet'):
        lang=ls.attrib.get('{http://www.w3.org/XML/1998/namespace}lang')
        value=ls.findtext('.//term')
        if lang=='en': en=value
        elif lang=='sv': svterm=value
    if en and svterm: terms.append((en,svterm))
miss=[]; checked=[]
forms={
 'merge request':r'sammanfogningsbegäran(?:den)?',
 'access token':r'(?:grupp|projekt)?åtkomsttoken',
 'group access token':r'gruppåtkomsttoken',
 'project access token':r'projektåtkomsttoken',
 'public key':r'offentlig(?:a)? nyckel(?:n|r)?',
 'runner':r'runners?',
 'exception':r'undantag',
 'client metadata document':r'klientmetadatadokument',
 'ratio':r'förhållande',
 'project topics':r'projektämnen',
 'work item':r'arbetsobjekt',
 'lockfile':r'låsfil',
}
for en,svterm in terms:
    pattern=re.compile(forms.get(en,re.escape(svterm)),re.I)
    relevant=[]
    for x in review:
        src=sources[x['stringId']]['text']; srcs=list(src.values()) if isinstance(src,dict) else [src]
        if any(re.search(r'(?<!\w)'+re.escape(en)+r'(?!\w)',s.split('|',1)[-1],re.I) for s in srcs):
            ts=list(x['plural'].values()) if 'plural' in x else [x['translation']]
            ok=any(pattern.search(t) for t in ts)
            relevant.append({'stringId':x['stringId'],'ok':ok})
            if not ok: miss.append({'source':en,'target':svterm,'stringId':x['stringId']})
    checked.append({'source':en,'target':svterm,'relevantStrings':len(relevant),'checked':relevant})
terms_report={'tbxXml':'valid','termCount':len(terms),'checks':checked,'misses':miss,'result':'passed' if not miss else 'review required'}
(P/'tbx-term-check.json').write_text(json.dumps(terms_report,ensure_ascii=False,indent=2)+'\n')
lint_report=json.loads((P/'l10n-lint.json').read_text())
spell_unknown=[x for x in (P/'hunspell-unknown.txt').read_text().splitlines() if x.strip()]
sv_text=(P/'svlang-check.txt').read_text()
natural=re.search(r'Naturlighetspoäng:\s*([0-9.]+)/10',sv_text)
summary={'entryCount':len(review),'msgfmtReviewedPoExit':msgfmt.returncode,'msgfmtReferencePotExit':potfmt.returncode,'l10nLintExit':lint.returncode,'l10nLintErrors':lint_report.get('errors'),'l10nLintWarnings':lint_report.get('warnings'),'l10nLintReviewedWarnings':lint_report.get('issues',[]),'hunspellUnknownWords':spell_unknown,'svlangNaturalnessScore':float(natural.group(1)) if natural else None,'svlangCheckExit':sv.returncode,'svlangWritingRulesExit':writing.returncode,'tbx':terms_report,'outputs':['msgfmt.log','pot-msgfmt.log','l10n-lint.json','hunspell-unknown.txt','svlang-check.txt','svlang-writing-rules.txt','tbx-term-check.json']}
(P/'validation-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
raise SystemExit(1 if msgfmt.returncode or potfmt.returncode or lint_report.get('errors') or spell_unknown or (natural and float(natural.group(1))<8.0) or writing.returncode or miss else 0)
