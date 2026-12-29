import polib,re,json,subprocess
from pathlib import Path
p=polib.pofile('website-docs-en.po')
v={}
for f in ['website-docs-sv-part01.tsv','website-docs-sv-part02.tsv','website-docs-sv-fixes.tsv','website-docs-sv-part03.tsv','website-docs-sv-part04.tsv','website-docs-sv-part05.tsv','website-docs-sv-part06.tsv','website-docs-sv-part07.tsv','website-docs-sv-part08.tsv']:
 for line in Path(f).read_text().splitlines():
  i,s=line.split('|',1)
  v[int(i)]=s.replace('\\n','\n')
for i in [78,80,81,85,86,87,88,90,91,92,94,95,97,98,99,100,103,107,112,113,114,115,129,130,133,134,138,139,203,208,212,214,221,222,223,224,239,243,247,250,253,262]:
 v[i]=p[i].msgid
# Translate explanatory comments in directory trees without changing filenames.
comments={
 'en-US is the F-Droid fallback language':'en-US är F-Droids reservspråk',
 'short description, max 80 chars, mandatory':'kort beskrivning, högst 80 tecken, obligatorisk',
 'full app description, max 4000 chars, mandatory':'fullständig appbeskrivning, högst 4 000 tecken, obligatorisk',
 'app name, max 50 chars':'appnamn, högst 50 tecken',
 'URL to a video introducing the app':'URL till en video som presenterar appen',
 'app icon':'appikon','promo banner, shown on top of the app desc in F-Droid client; landscape':'reklambanner som visas överst i appbeskrivningen i F-Droid-klienten, liggande format',
 '"icon" for TV devices, currently not used':'"ikon" för TV-enheter, används för närvarande inte',
 'you may add different screenshots for different screen sizes':'du kan lägga till olika skärmbilder för olika skärmstorlekar',
 'must correspond to versionCode, literally, no padding':'måste motsvara versionCode exakt, utan utfyllnad',
 'if the version code was set to 100100':'om versionskoden angavs till 100100',
 'max 500 chars':'högst 500 tecken','other locale codes':'andra språkkoder',
 'localized metadata is always preferred by the client':'klienten föredrar alltid lokaliserade metadata',
 'Developer email / AuthorEmail':'Utvecklarens e-post / AuthorEmail',
 'Developer website / AuthorWebSite':'Utvecklarens webbplats / AuthorWebSite',
 'latest changelog':'senaste ändringsloggen','en-US is the default locale in F-Droid':'en-US är standardspråket i F-Droid',
 'alternative changelog location; single file, no .txt':'alternativ plats för ändringsloggen, en enda fil utan .txt',
 '1 image, usually 512x512':'1 bild, vanligen 512x512',
 '1 image, usually 1024x500':'1 bild, vanligen 1024x500',
 'other locales':'andra språk'
}
for i in [39,52,64]:
 s=p[i].msgid
 for a,b in comments.items():s=s.replace(a,b)
 v[i]=s
v[54]=v[54].replace("som driver egna", "som driver\n egna").replace("Skärmbilder får", "Skärmbilder\nfår")
v[69]=v[69].replace("skriver båda", "skriver\n   båda")
for i in [5,40,43,45,63]:
 v[i]=v[i].rstrip(".") + ":"
for i in [54,59]:
 v[i]=v[i].replace("**Obs!**","**Obs**:")
v[109]=v[109].replace("För att uppmuntra", chr(10)+"För att uppmuntra").replace("Hela appsamlingen", chr(10)+"Hela appsamlingen").replace(chr(92)+"n", chr(10))
v[111]=v[111].replace("huvudsteg är ", "huvudsteg är följande: ")
v[127]=v[127].rstrip(": ") + ": <https://gitlab.com/fdroid/f-droid.org-transparency-log>"
v[191]=v[191].rstrip(".") + ":"
for i in [203,212,214]:
 v[i]=v[i].replace("Get it on F-Droid","Hämta på F-Droid")
for i in [227,233]:
 v[i]=v[i].rstrip(".") + ":"
v[245]=v[245].rstrip(".") + ":"
v[255]=v[255].rstrip(".") + "!"
v[257]=v[257].replace("steg för steg med", "steg för steg: ")
v[268]=v[268].replace("liknande modell.", "liknande modell:")
v[274]=v[274].replace("en lösning som", "ett upplägg med")
for i in [282,283,284,285]:
 v[i]=v[i].rstrip(".")
v[274]="Ett annat alternativ är Sigul, en lösning från [Fedora](https://pagure.io/sigul) som [omfattar tre datorer](http://www.devops-blog.net/koji/gpg-signing-rpms-with-sigul-signing-server-koji-integration)."
for i in [305,307,*range(321,395),396,398,401,404,407,409,414,416,418,420,422,424,428,430,432,434]: v[i]=p[i].msgid
assert set(range(435))==set(v),(set(range(435))-set(v),set(v)-set(range(435)))
for i,e in enumerate(p):
 if i in v:
  s=v[i].rstrip()+ ('\n' if e.msgid.endswith('\n') else '')
  e.msgstr=s
  e.flags=[x for x in e.flags if x!='fuzzy']
p.metadata.update({'Language':'sv','Language-Team':'Swedish','Plural-Forms':'nplurals=2; plural=(n != 1);','Content-Type':'text/plain; charset=UTF-8'})
p.save('website-docs-sv-part07.po')
t='\n'.join(v[i] for i in sorted(v))
Path('website-docs-part07-text.txt').write_text(t)
cmds={'msgfmt':['msgfmt','--check-format','-o','/dev/null','website-docs-sv-part07.po'],'lint':['l10n-lint','--format','json','website-docs-sv-part07.po'],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file','website-docs-part07-text.txt'],'svengelska':['svlang','--json','svengelska','--file','website-docs-part07-text.txt']}
res={}
for k,c in cmds.items():
 r=subprocess.run(c,input=t if k=='hunspell' else None,text=True,capture_output=True,timeout=120)
 Path('website-docs-part07-'+k+'.out').write_text(r.stdout)
 Path('website-docs-part07-'+k+'.err').write_text(r.stderr)
 res[k]=r.returncode
Path('website-docs-part07-checks.json').write_text(json.dumps({'total':len(p),'translated':len(p.translated_entries()),'checks':res},indent=2))
print(res)
