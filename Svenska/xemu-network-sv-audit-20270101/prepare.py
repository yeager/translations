from pathlib import Path
import polib
f=Path('ui/xui/main-menu.cc');s=f.read_text()
pairs={
 'Network interface':'Nätverksgränssnitt',
 'Host network interface to bridge with':'Värdens nätverksgränssnitt att brygga till',
 'Remote Address':'Fjärradress',
 'Destination addr:port to forward packets to (1.2.3.4:9968)':'Måladress och port för vidarebefordrade paket (1.2.3.4:9968)',
 'Bind Address':'Bindningsadress',
 'Local addr:port to receive packets on (0.0.0.0:9968)':'Lokal adress och port för att ta emot paket (0.0.0.0:9968)',
}
for k in pairs:
 x='"'+k+'"';assert s.count(x)==1,(k,s.count(x));s=s.replace(x,'N_('+x+')')
old='const char *msg = "npcap library could not be loaded.\\n"\n                          "To use this backend, please install npcap.";'
new='const char *msg = _("npcap library could not be loaded.\\n"\n                            "To use this backend, please install npcap.");'
assert s.count(old)==1;s=s.replace(old,new);f.write_text(s)
pairs['npcap library could not be loaded.\nTo use this backend, please install npcap.']='Det gick inte att läsa in npcap-biblioteket.\nInstallera npcap för att använda den här bakänden.'
po=Path('po/sv.po');p=polib.pofile(str(po))
with po.open('a') as out:
 for k,v in pairs.items():
  assert p.find(k) is None,k
  out.write('\n'+str(polib.POEntry(msgid=k,msgstr=v,occurrences=[('ui/xui/main-menu.cc','')]))+'\n')
po.write_bytes(po.read_bytes().rstrip(b'\n')+b'\n')
