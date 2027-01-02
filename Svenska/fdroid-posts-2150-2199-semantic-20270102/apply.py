from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={2152: [('särskilt via wifi', 'särskilt via Wi-Fi')], 2153: [('vilket tillstånd wifi befinner sig i', 'vilket läge Wi-Fi är i')], 2155: [('USB OTG-minnen', 'USB-OTG-minnen')], 2157: [('Stödet för USB OTG är nytt och befinner sig i alfa', 'Stödet för USB OTG är nytt och befinner sig i alfastadiet')], 2165: [('”Bus factor” är ett viktigt mått på ett projekt för fri programvaras hälsa', '”Bussfaktor” (bus factor) är ett viktigt mått på hur motståndskraftigt ett projekt för fri programvara är')], 2166: [('Webbplatsens bygg- och driftsättningsprocess körs nu hos', 'Webbplatsens bygg- och driftsättningsprocess drivs nu av')], 2170: [('Det förbättrar också möjligheten att ta över underhållet', 'Det höjer också projektets bussfaktor')], 2172: [('En sista sak. Om du någon gång undrat', 'En sista sak. Om du någon gång har undrat')], 2174: [('reproducerbara byggen, den avslutade diskussionen', 'information om reproducerbara byggen, den avslutade diskussionen')]}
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
