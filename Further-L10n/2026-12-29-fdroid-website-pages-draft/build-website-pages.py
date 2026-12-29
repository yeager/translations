import polib,pathlib,re,collections,json,subprocess
P=pathlib.Path
p=polib.pofile('website-pages-en.po')
v={int(i):s for i,s in (l.split('|',1) for l in P('website-pages-sv.tsv').read_text().splitlines())}
for i in [29,31,39,53,192,200,203,224]:
 v[i]=p[i].msgid
replacements={
32:[('Follow us on our Mastodon and join the conversation.','Följ oss på Mastodon och delta i samtalet.')],
33:[('To see all of the F-Droid Matrix rooms, join the "space" that groups all F-Droid related rooms together at ','Om du vill se alla F-Droids Matrix-rum kan du gå med i det ”utrymme” som samlar alla F-Droid-relaterade rum på ')],
34:[('Join our free software conversations and get support on Discourse.','Delta i våra samtal om fri programvara och få support på Discourse.')],
35:[('There is also a Matrix bridge to Telegram, to join it click ','Det finns också en Matrix-brygga till Telegram. Klicka på '),('this link','den här länken'),('. To join Telegram group chat, click ','. för att gå med. Klicka på ')],
36:[('XMPP users can join via a ','XMPP-användare kan gå med via en '),(' gateway that connects to IRC. The easiest way is to ask your XMPP server admin to host one, but if not possible, try one of the public ones. Copy and paste the address in your XMPP clients channel input field ','-gateway som ansluter till IRC. Det enklaste är att be administratören för din XMPP-server att driva en sådan. Om det inte går kan du prova någon av de offentliga. Kopiera och klistra in adressen i kanalfältet i din XMPP-klient '),('hosted by ','drivs av ')],
37:[('Join the ','Gå med i kanalen '),(' channel on ',' på '),('Or click ','Eller klicka '),('here','här'),(' to join the web chat but set a proper nickname, not ',' för att gå med i webbchatten, men välj ett riktigt smeknamn, inte ')],
38:[('Email:','E-post:'),('You can reach the team via email at ','Du kan nå teamet via e-post på '),('Support questions are much more likely to be answered on the forum or #fdroid channel.','Supportfrågor får du mycket större chans att få besvarade på forumet eller i kanalen #fdroid.')]
}
for i,rs in replacements.items():
 s=p[i].msgid
 for a,b in rs:s=s.replace(a,b)
 v[i]=s
v[35]=v[35].replace('To join Telegram group chat, click ','Klicka på ').replace('den här länken</a>.</details>','den här länken</a> för att gå med i Telegram-gruppen.</details>')
v[35]=v[35].replace("</a>. för", "</a> för")
v[36]=v[36].replace(" or <tt>", " eller <tt>").replace("volunteers at ", "frivilliga på ")
v[37]=v[37].replace("#fdroid on OFTC", "#fdroid på OFTC")
v[7]="I 15 år har F-Droid varit mer än en appbutik: det har varit en gemenskap."
v[13]=v[13].rstrip(".") + "."
v[204]=p[204].msgid.replace('Taler Logo','Taler-logotyp')
v[226]=p[226].msgid.replace('Or buy a 👕 T-shirt 👕 from','Eller köp en 👕 t-shirt 👕 från').replace('F-Droid will receive 3€ per shirt sold.','F-Droid får 3 € per såld tröja.')
for i,a,b in [(265,'Your repo can serve all types of media','Ditt förråd kan erbjuda alla slags medier'),(266,'Editing your package store details never was easier','Det har aldrig varit enklare att redigera uppgifterna i din appbutik'),(267,'Creating a repo just takes you two clicks','Det tar bara två klick att skapa ett förråd'),(268,'You have many possibilities where to upload your repo','Du har många alternativ för var du kan ladda upp ditt förråd')]:
 v[i]=p[i].msgid.replace(a,b)
assert set(v)==set(range(len(p))), sorted(set(range(len(p)))-set(v))
for i,e in enumerate(p):
 s=v[i].replace('CONTRTRIBUTING.md','CONTRIBUTING.md').replace('CONTRIBUTING.md','CONTRIBUTING.md')
 # Keep link destinations identical to the source when only the label is translated.
 src=re.findall(r'\]\(([^)]+)\)',e.msgid)
 dst=re.findall(r'\]\(([^)]+)\)',s)
 if len(src)==len(dst):
  it=iter(src)
  s=re.sub(r'\]\(([^)]+)\)',lambda m:']('+next(it)+')',s)
 s=s.rstrip() + ("\n" if e.msgid.endswith("\n") else "")
 e.msgstr=s
 e.flags=[x for x in e.flags if x!='fuzzy']
p.metadata.update({'Language':'sv','Language-Team':'Swedish','Plural-Forms':'nplurals=2; plural=(n != 1);','Content-Type':'text/plain; charset=UTF-8'})
p.save('website-pages-sv.po')
t='\n'.join(e.msgstr for e in p)
P('website-pages-text.txt').write_text(t)
cmds={'msgfmt':['msgfmt','--check-format','-o','/dev/null','website-pages-sv.po'],'lint':['l10n-lint','--format','json','website-pages-sv.po'],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file','website-pages-text.txt'],'svengelska':['svlang','--json','svengelska','--file','website-pages-text.txt']}
res={}
for k,c in cmds.items():
 r=subprocess.run(c,input=t if k=='hunspell' else None,text=True,capture_output=True,timeout=120)
 P('website-pages-'+k+'.out').write_text(r.stdout);P('website-pages-'+k+'.err').write_text(r.stderr);res[k]=r.returncode
P('website-pages-checks.json').write_text(json.dumps({'entries':len(p),'translated':len(p.translated_entries()),'checks':res},indent=2))
print(len(p),len(p.translated_entries()),res)
