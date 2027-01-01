from pathlib import Path
import polib
f=Path('ui/xui/main-menu.cc');s=f.read_text()
a=s.index('void MainMenuNetworkView::DrawNatOptions');b=s.index('void MainMenuNetworkView::DrawUdpOptions',a);part=s[a:b]
for k in ['Port Forwarding','Configure xemu to forward connections to guest on these ports']:
 x='"'+k+'"';assert part.count(x)==1;part=part.replace(x,'N_('+x+')')
for k in ['Host Port','Guest Port','Protocol','Action']:
 x='ImGui::TableSetupColumn("'+k+'")';assert part.count(x)==1;part=part.replace(x,'ImGui::TableSetupColumn(_("'+k+'"))')
f.write_text(s[:a]+part+s[b:])
trans={'Port Forwarding':'Portvidarebefordran','Configure xemu to forward connections to guest on these ports':'Konfigurera xemu för att vidarebefordra anslutningar till gästen på dessa portar','Host Port':'Värdport','Guest Port':'Gästport','Protocol':'Protokoll','Action':'Åtgärd'}
po=Path('po/sv.po');p=polib.pofile(str(po))
with po.open('a') as out:
 for k,v in trans.items():
  assert p.find(k) is None,k
  out.write('\n'+str(polib.POEntry(msgid=k,msgstr=v,occurrences=[('ui/xui/main-menu.cc','')]))+'\n')
po.write_bytes(po.read_bytes().rstrip(b'\n')+b'\n')
