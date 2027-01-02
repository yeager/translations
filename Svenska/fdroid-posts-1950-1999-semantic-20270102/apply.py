from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1950: [('Tillståndsnyckelord', 'Statusnyckelord')], 1952: [('skydd mot att filtyper som filtrerats bort raderas', 'skydd mot att filer av bortfiltrerade typer raderas')], 1953: [('rulla appfältet', 'rulla i appfältet')], 1958: [('webbsökleverantörer', 'webbsöktjänster')], 1962: [('automatisk tilläggning till listan', 'automatiskt tillägg av objekt till listan')], 1986: [('Mikrofonen är nu valfri', 'Det är nu valfritt att använda mikrofonen')], 1989: [('ta emot och skicka till SegWit-adresser', 'ta emot betalningar på och skicka från SegWit-adresser')], 1990: [('kontaktaviseringarnas inställningar', 'inställningar för kontaktaviseringar')], 1997: [('med import och export av filsystem', 'med stöd för att importera och exportera filsystem')], 1999: [('öppna fliken ”Versioner”', 'fälla ut fliken ”Versioner”')]}
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,repls in fix.items():
 e=po[i];old=e.msgstr
 for a,b in repls:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(index=i,source=e.msgid,context=e.msgctxt,before=old,after=e.msgstr))
 focus.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
fd,tmp=tempfile.mkstemp(dir=dest.parent)
with os.fdopen(fd,'w') as f:f.write(str(po))
os.chmod(tmp,dest.stat().st_mode & 0o777);os.replace(tmp,dest)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
