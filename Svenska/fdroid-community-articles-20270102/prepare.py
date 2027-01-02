from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'Vote now and make F-Droid': [('Rösta nu och gör F-Droid till en högprioriterad fråga för FSF','Rösta nu och gör F-Droid till ett av FSF:s högprioriterade projekt')],
'Given how the focus of this whole year': [('och som hela året fortsatt att leverera','och som hela året har fortsatt att leverera')],
'Anyone can submit a "request for packaging"': [('Grundupplevelsen är bekant','Sättet att använda tjänsten är bekant'),('Därför har RFP:s ärendehanterare användare med mindre teknisk erfarenhet.','Därför används RFP:s ärendehanterare även av personer med mindre teknisk erfarenhet.')],
'_issuebot_ also provides a JSON API': [('Det kan kombineras med','Detta API kan kombineras med'),('Det finns två ingångar','Det finns två ingångar:')],
'Here is an excerpt of the Application ID entry point': [('ingången för app-ID','ingångspunkten för app-ID')],
'The ultimate entry is a catalog': [('i en viss app vid en viss körning, identifierad med GitLab CI-jobbets ID','i en viss app under en körning som identifieras av GitLab CI-jobbets ID'),('hela samlingen filer','hela samlingen av filer')]
}
changes=[]
for prefix,subs in rules.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0];s=e.msgstr
 for a,b in subs:
  assert a in s,a
  s=s.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=s));e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
