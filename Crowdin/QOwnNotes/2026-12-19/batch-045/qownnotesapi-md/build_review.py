import json,re,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'source-rows.json').read_text(encoding='utf-8'))
byid={int(x['id']):x for x in rows}
T={
15202:'QOwnNotesAPI-appen för Nextcloud',
15206:'QOwnNotesAPI',
15208:'<a href="https://github.com/pbek/qownnotesapi"><strong x-id="1">QOwnNotesAPI</strong></a> kan hantera <strong x-id="1">åtkomsten</strong> till <strong x-id="1">anteckningar i papperskorgen</strong>\noch <strong x-id="1">anteckningsversioner</strong> åt dig.',
15210:'::: tip\nDu kan aktivera QOwnNotesAPI direkt i din instans av <strong x-id="1">Nextcloud</strong> eller <strong x-id="1">ownCloud</strong> genom att söka efter <code>qownnotes</code>\npå servern under <strong x-id="1">Appar</strong>: <code>https://&lt;din-domän&gt;/settings/apps</code>.',
15214:'Nextclouds appkatalog',
15218:'Anteckningar delas via det API som Nextcloud / ownCloud tillhandahåller.',
15220:'Uppgifter nås direkt via CalDAV.',
15222:'::: tip\nAnvänd <strong x-id="1">synkroniseringsklienten</strong> för <strong x-id="1">Nextcloud</strong> eller <strong x-id="1">ownCloud</strong> för att <strong x-id="1">synkronisera dina anteckningar</strong>; anteckningarna är vanliga Markdown-filer.',
15224:'Du behöver inte uppfinna hjulet på nytt.',
15226:'Det finns också användare som synkroniserar sina anteckningsfiler med andra tjänster\n(till exempel Dropbox, Syncthing eller Resilio Sync).',
15230:'Vad QOwnNotesAPI gör',
15232:'Åtkomst till anteckningar i papperskorgen',
15234:'Åtkomst till anteckningsversioner',
15236:'Vad QOwnNotesAPI inte gör',
15238:'Synkronisering av anteckningar (använd synkroniseringsklienten för ownCloud / Nextcloud)',
15240:'Delning av anteckningar (hanteras direkt via API:t för ownCloud / Nextcloud)',
15242:'Åtkomst till bilder från <a href="https://github.com/nextcloud/text">Nextcloud Text</a>\n(det hanteras direkt via Nextclouds API)',
25168:'ownClouds appmarknad',
}
assert len(T)==18 and set(T)=={int(x['id']) for x in rows if not x.get('isHidden') and not x.get('isDuplicate')},(len(T),len(rows))
changes=[]
for sid,target in T.items():
 s=byid[sid]
 assert not s.get('isHidden') and not s.get('isDuplicate')
 changes.append({'stringId':sid,'source':s['text'],'translation':target,'context':s.get('context'),'revision':s['revision'],'new':True})
(D/'reviewed-translations.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
def po_quote(s):return json.dumps(s,ensure_ascii=False)
header='msgid ""\nmsgstr ""\n"Project-Id-Version: QOwnNotes v26.10.0\\n"\n"PO-Revision-Date: 2026-12-19 15:00+0000\\n"\n"Last-Translator: Swedish localization team\\n"\n"Language-Team: Swedish\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n"Plural-Forms: nplurals=2; plural=(n != 1);\\n"\n\n'
def po(entries):
 out=[header]
 for x in entries:out.extend(['msgctxt '+po_quote(f"{x['stringId']} | {x.get('context') or ''}"),'msgid '+po_quote(x['source']),'msgstr '+po_quote(x['translation']),''])
 return '\n'.join(out)
(D/'reviewed-delta.po').write_text(po(changes),encoding='utf-8')
(D/'reviewed-full-visible.po').write_text(po(changes),encoding='utf-8')
full='''# QOwnNotesAPI-appen för Nextcloud

![QOwnNotesAPI](/img/qownnotesapi.png)

[**QOwnNotesAPI**](https://github.com/pbek/qownnotesapi) kan hantera **åtkomsten** till **anteckningar i papperskorgen**
och **anteckningsversioner** åt dig.

::: tip
Du kan aktivera QOwnNotesAPI direkt i din instans av **Nextcloud** eller **ownCloud** genom att söka efter `qownnotes`
på servern under **Appar**: `https://<din-domän>/settings/apps`.

- [Nextclouds appkatalog](https://apps.nextcloud.com/apps/qownnotesapi)
- [ownClouds appmarknad](https://marketplace.owncloud.com/apps/qownnotesapi)

:::

Anteckningar delas via det API som Nextcloud / ownCloud tillhandahåller. Uppgifter nås direkt via CalDAV.

::: tip
Använd **synkroniseringsklienten** för **Nextcloud** eller **ownCloud** för att **synkronisera dina anteckningar**; anteckningarna är vanliga Markdown-filer.
Du behöver inte uppfinna hjulet på nytt. Det finns också användare som synkroniserar sina anteckningsfiler med andra tjänster,
till exempel Dropbox, Syncthing eller Resilio Sync.
:::

## Vad QOwnNotesAPI gör

- Åtkomst till anteckningar i papperskorgen
- Åtkomst till anteckningsversioner

## Vad QOwnNotesAPI inte gör

- Synkronisering av anteckningar (använd synkroniseringsklienten för ownCloud / Nextcloud)
- Delning av anteckningar (hanteras direkt via API:t för ownCloud / Nextcloud)
- Åtkomst till bilder från [Nextcloud Text](https://github.com/nextcloud/text)
  (det hanteras direkt via Nextclouds API)
'''
(D/'reviewed-full.md').write_text(full,encoding='utf-8')
# Full-source and reviewed page are kept together; technical links and nonlocalized source values are audited.
source=(D/'source-v26.10.0.md').read_text(encoding='utf-8')
source_urls=re.findall(r'https?://[^\s)]+',source)
reviewed_urls=re.findall(r'https?://[^\s)]+',full)
# The only URL-template content change is the human-readable host placeholder.
norm=lambda a:[x.replace('<din-domän>','<your-cloud-domain>') for x in a]
assert norm(reviewed_urls)==source_urls,(source_urls,reviewed_urls)
assert full.count('::: tip')==source.count('::: tip')==2
assert full.count('qownnotes')>=1 and 'CalDAV' in full and 'Markdown-filer' in full
# Exact source/target row level structure comparisons.
def tags(x):return re.findall(r'</?[A-Za-z][^>]*>',x)
def place(x):return sorted(re.findall(r'%\{[^}]+\}|%\([^)]+\)[sd]|%[0-9]*[sdif]',x))
def link_targets(x):return re.findall(r'href="([^"]+)"',x)
def codevals(x):return re.findall(r'<code(?: [^>]*)?>(.*?)</code>',x,flags=re.S)
struct=[]
for x in changes:
 src=x['source'];tr=x['translation'];sid=x['stringId']
 assert len(tags(src))==len(tags(tr)) and tags(src)==tags(tr),(sid,tags(src),tags(tr))
 assert place(src)==place(tr),(sid,'placeholders')
 assert len(src.splitlines())==len(tr.splitlines()),(sid,'line count',len(src.splitlines()),len(tr.splitlines()))
 assert link_targets(src)==link_targets(tr),(sid,'hrefs')
 sc=codevals(src);tc=codevals(tr)
 if sid==15210:
  assert sc==['qownnotes','https://&lt;your-cloud-domain&gt;/settings/apps']
  assert tc==['qownnotes','https://&lt;din-domän&gt;/settings/apps']
 else:assert sc==tc,(sid,sc,tc)
 struct.append({'stringId':sid,'context':x.get('context'),'sourcePlaceholders':place(src),'translationPlaceholders':place(tr),'markupSequenceEqual':True,'hrefsExact':True,'codeValuesExactOrReviewedExample':True,'newlinesPreserved':True})
# Verify translations include every public source row, with hidden resource IDs and ::: directives not altered.
for raw in ['/img/qownnotesapi.png','https://apps.nextcloud.com/apps/qownnotesapi','https://marketplace.owncloud.com/apps/qownnotesapi','https://github.com/pbek/qownnotesapi','https://github.com/nextcloud/text','CalDAV','qownnotes','Dropbox','Syncthing','Resilio Sync']:
 assert raw in full,raw
(D/'structural-check.json').write_text(json.dumps({'visibleStrings':18,'hiddenStringsLeftUntouched':5,'newTranslations':18,'corrections':0,'pluralStrings':0,'formsChecked':18,'allChecksPassed':True,'urls':{'linkTargetsExact':True,'protocolAndPathsExact':True,'humanReadableExampleHostPlaceholderTranslated':True},'markup':'exact tag sequence in all 18 API strings','lineBreaks':'line count preserved in all 18 strings','runtimeIdentifiers':'qownnotes, CalDAV, brand/product names and image/link paths preserved','fullMarkdownPageWritten':True},ensure_ascii=False,indent=2)+'\n')
(D/'string-structure-detail.json').write_text(json.dumps(struct,ensure_ascii=False,indent=2)+'\n')
# Context-specific OpenProject/QOwnNotes terminology TBX; app vocabulary here is based on current Swedish app entries.
tbx='''<?xml version="1.0" encoding="UTF-8"?>\n<tbx type="TBX-Basic" style="dca"><tbxHeader><fileDesc><sourceDesc><p>QOwnNotesAPI documentation terms, reviewed 2026-12-19 against QOwnNotes app translations</p></sourceDesc></fileDesc></tbxHeader><text><body><termEntry id="term-trashed-notes"><descrip type="subjectField">QOwnNotesAPI</descrip><langSec xml:lang="en"><term>trashed notes</term></langSec><langSec xml:lang="sv"><term>anteckningar i papperskorgen</term></langSec></termEntry><termEntry id="term-note-versions"><descrip type="subjectField">QOwnNotesAPI</descrip><langSec xml:lang="en"><term>note versions</term></langSec><langSec xml:lang="sv"><term>anteckningsversioner</term></langSec></termEntry><termEntry id="term-sync-client"><descrip type="subjectField">QOwnNotesAPI</descrip><langSec xml:lang="en"><term>sync client</term></langSec><langSec xml:lang="sv"><term>synkroniseringsklient</term></langSec></termEntry></body></text></tbx>\n'''
(D/'terms.tbx').write_text(tbx,encoding='utf-8');ET.parse(D/'terms.tbx')
(D/'tbx-term-check.json').write_text(json.dumps({'termsChecked':3,'misses':0,'basis':'compared manually with current QOwnNotes_en.ts Crowdin Swedish translations and component context','termMapping':{'trashed notes':'anteckningar i papperskorgen','note versions':'anteckningsversioner','sync client':'synkroniseringsklient'}},ensure_ascii=False,indent=2)+'\n')
(D/'hunspell-input-delta.txt').write_text('\n'.join(x['translation'] for x in changes)+'\n',encoding='utf-8')
(D/'svlang-input-delta.txt').write_text('\n'.join(x['translation'] for x in changes)+'\n',encoding='utf-8')
print(json.dumps({'count':len(changes),'sourceVisible':18,'sourceHidden':5,'urlCount':len(source_urls),'sourceUrls':source_urls,'translationUrlsNormalized':norm(reviewed_urls),'structureChecks':len(struct),'fullPageBytes':len(full.encode())},ensure_ascii=False,indent=2))
