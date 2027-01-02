from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
changes=[]
substitutions={
'En sak som gjorde GNU/Linux-distributioner så populära är att beroendehanteringen var inbyggd':'En sak som gjorde GNU/Linux-distributioner så populära är att beroendehanteringen är inbyggd',
'Debians förråd':'Debians paketförråd',
}
targets=po[3128:3131]
assert targets[0].msgid.startswith('One thing that made GNU/Linux')
assert targets[1].msgid.startswith('Over the years there have been')
assert targets[2].msgid.startswith('We are now [removing support]')
new={}
for e in targets:
 s=e.msgstr
 if e is targets[0]:
  for a,b in substitutions.items():s=s.replace(a,b)
 if e is targets[1]:
  s=s.replace('F-Droids senaste experiment var','F-Droids senaste försök med beroendehantering var').replace('Nu är det tydligt bättre','Nu är det klart att det är bättre').replace('Android-integrerad upplevelse vid installation av de grundläggande beroendena','upplevelse som är anpassad för Android när de grundläggande beroendena konfigureras')
 if e is targets[2]:
  s=s.replace('ta bort de små men verkliga säkerhetsriskerna','undanröja de små men verkliga säkerhetsriskerna').replace('[varumärkesanpassade]','[med eget varumärke anpassade]').replace('förgreningar fortfarande','forkar fortfarande')
  s=s.replace('[med eget varumärke anpassade]({{ site.baseurl }}/docs/Whitelabel_Builds/) forkar','[varumärkesanpassade]({{ site.baseurl }}/docs/Whitelabel_Builds/) versioner av klienten')
 assert s!=e.msgstr
 changes.append({'source':e.msgid,'before':e.msgstr,'after':s,'context':e.msgctxt})
 e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
