import polib,xml.etree.ElementTree as ET,subprocess
e=next(x for x in ET.parse('yumaplayer-sv-454.xml').getroot() if x.get('name')=='n_selected')
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
p.append(polib.POEntry(msgctxt='n_selected',msgid='%d selected',msgid_plural='%d selected',msgstr_plural={i:q.text for i,q in enumerate(e)},flags=['c-format']))
p.save('yumaplayer-plural-454.po')
for cmd in [['msgfmt','--check','-o','/dev/null','yumaplayer-plural-454.po'],['l10n-lint','--format','json','yumaplayer-plural-454.po'],['svlang','--json','check','--file','yumaplayer-plural-454.po'],['hunspell','-d','sv_SE','-l']]:
 r=subprocess.run(cmd,input='\n'.join(q.text for q in e) if cmd[0]=='hunspell' else None,text=True,capture_output=True)
 open('yuma-plural-454-'+cmd[0]+'.txt','w').write(r.stdout+r.stderr)
 print(cmd[0],r.returncode)
