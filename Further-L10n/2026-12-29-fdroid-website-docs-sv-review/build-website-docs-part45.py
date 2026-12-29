import polib,re,json,subprocess
from pathlib import Path
p=polib.pofile('website-docs-en.po')
v={}
for f in ['website-docs-sv-part01.tsv', 'website-docs-sv-part02.tsv', 'website-docs-sv-fixes.tsv', 'website-docs-sv-part03.tsv', 'website-docs-sv-part04.tsv', 'website-docs-sv-part05.tsv', 'website-docs-sv-part06.tsv', 'website-docs-sv-part07.tsv', 'website-docs-sv-part08.tsv', 'website-docs-sv-part09.tsv', 'website-docs-sv-part10.tsv', 'website-docs-sv-part11.tsv', 'website-docs-sv-part12.tsv', 'website-docs-sv-part13.tsv', 'website-docs-sv-part14.tsv', 'website-docs-sv-part15.tsv', 'website-docs-sv-part16.tsv', 'website-docs-sv-part17.tsv', 'website-docs-sv-part18.tsv', 'website-docs-sv-part19.tsv', 'website-docs-sv-part20.tsv', 'website-docs-sv-part21.tsv', 'website-docs-sv-part22.tsv', 'website-docs-sv-part23.tsv', 'website-docs-sv-part24.tsv', 'website-docs-sv-part25.tsv', 'website-docs-sv-part26.tsv', 'website-docs-sv-part27.tsv', 'website-docs-sv-part28.tsv', 'website-docs-sv-part29.tsv', 'website-docs-sv-part30.tsv', 'website-docs-sv-part31.tsv', 'website-docs-sv-part32.tsv', 'website-docs-sv-part33.tsv', 'website-docs-sv-part34.tsv', 'website-docs-sv-part35.tsv', 'website-docs-sv-part36.tsv', 'website-docs-sv-part37.tsv', 'website-docs-sv-part38.tsv', 'website-docs-sv-part39.tsv', 'website-docs-sv-part40.tsv', 'website-docs-sv-part41.tsv', 'website-docs-sv-part42.tsv', 'website-docs-sv-part43.tsv', 'website-docs-sv-part44.tsv', 'website-docs-sv-part45.tsv', 'website-docs-sv-part46.tsv']:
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
for i in [921,923,925,880,881,882,905,907,909,911,913,915,917,919,810,710,712,714,717,668,670,673,675,681,683,690,692,696,699,701,703,707,305,307,*range(321,395),396,398,401,404,407,409,414,416,418,420,422,424,428,430,432,434,436,440,449,451,453,454,455,459,464,466,467,468,470,474,477,479,481,483,486,490,493,496,500,502,505,507,511,514,516,521,523,529,532,535,539,542,544,548,550,552,555,557,559,563,565,567,569,571,573,585,587,589,593,602,615,618,620,623,626,628,641,642,643,646,649,652]: v[i]=p[i].msgid
import re
for i in [469,471,472,473,475,476,478,480,482,484,485,487,488,489,491,492,494,495,497,498,499,501,503,504,506,508,509,510,512,513,515,517,518,519,520,522,524,525,526,527,528,530,531,533,534,536,537,538,540,541,543,545,546,547,549,551,553,554,556,558,560,561,562,564,566]:
 src=p[i].msgid
 lines=src.rstrip(chr(10)).splitlines()
 n=len(lines)
 words=re.findall(r'`[^`]*`|\S+',v[i])
 out=[]
 for j in range(n):
  prefix=(':   ' if j==0 and src.startswith(':   ') else '    ' if src.startswith('    ') else '  ' if src.startswith('  ') else '')
  take=len(words) if j==n-1 else max(1, round(len(words)/(n-j)))
  out.append(prefix+' '.join(words[:take]));words=words[take:]
 v[i]=chr(10).join(out)+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [469,471,472,473,475,476,478,480,482,484,485,487,488,489,491,492,494,495,497,498,499,501,503,504,506,508,509,510,512,513,515,517,518,519,520,522,524,525,526,527,528,530,531,533,534,536,537,538,540,541,543,545,546,547,549,551,553,554,556,558,560,561,562,564,566]:
 v[i]=re.sub(r"(`) +([.,:;!?])",r"\1\2",v[i])
v[473]=v[473].rstrip().rstrip(".") + ":" + chr(10)
v[475]=v[475].rstrip().rstrip(".") + " (för äldre versioner)" + chr(10)
v[487]=v[487].replace(chr(96)+"prebuild"+chr(96),"["+chr(96)+"prebuild"+chr(96)+"](#build_prebuild)")
v[488]=v[488].replace("bygge, ", "bygge: ")
for i,marker in [(509,"binary: https://"),(518,"prebuild: echo")]:
 tick=chr(96)
 pos=v[i].rfind(tick+marker)
 if pos>=0:
  head=v[i][:pos].rstrip()
  tail=v[i][pos:].strip()
  head=head.replace(chr(10)+"    "," ",1)
  v[i]=head+chr(10)+"    "+tail+chr(10)
for i in [572,574,575,576,577,578,579]:
 v[i]=v[i].rstrip()+chr(10)*(len(p[i].msgid)-len(p[i].msgid.rstrip(chr(10))))
v[554]=v[554].replace("Till exempel ger ", "Exempel: ").replace(" resultatet ", " ger ")
for i in [597,598,599,600,607,609,610,611,613,614]:
 src=p[i].msgid
 n=len(src.rstrip(chr(10)).splitlines())
 words=re.findall(r"`[^`]*`|\S+",v[i])
 out=[]
 for j in range(n):
  take=len(words) if j==n-1 else max(1,round(len(words)/(n-j)))
  out.append("  "+" ".join(words[:take]));words=words[take:]
 v[i]=chr(10).join(out)+chr(10)*(len(src)-len(src.rstrip(chr(10))))
 v[i]=re.sub(r"(`) +([.,:;!?])",r"\1\2",v[i])
v[586]=v[586].replace("Inga APK-filer eller källkodsarkiv tas bort. För att", "Inga APK-filer eller källkodsarkiv tas bort: för att")
for i,caption in [(635,"Flutter-app med §pubspec.yaml§ i förrådets rot"),(636,"Använd Git-taggen som versionsnamn"),(637,"Ett reguljärt uttryck för att hämta versionsnamnet från taggen kan anges valfritt"),(638,"Om ingen fil för versionskoden har angetts kan kod och namn hämtas från taggen"),(639,"Obs! Använd enkla citattecken runt hela värdet om du lämnar §vercode-location§ tomt")]:
 v[i]=caption.replace("§",chr(96))+p[i].msgid[p[i].msgid.index(": "+chr(96)):]
v[656]=v[656].rstrip(".") + ":"
for i in [665,666,667,669,671,672,674,676,677,678,679,680,682,684,685,686,687,688,689,691,693,694,695,697,698,700,702,704,705,706,708,709]:
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
v[665]=v[665].replace("Bidrag för andra plattformar är välkomna!","(Bidrag för andra plattformar är välkomna!).")
v[678]=v[678].replace("Om du är intresserad", "(Om du är intresserad").rstrip(".") + ")"
v[687]=v[687].replace("byggs om från grunden med alternativet ", "byggs om från grunden med alternativet: ")
v[694]=v[694].replace("göra det nu. Se ", "göra det nu. Följ anvisningarna här: ")
for i in [711,713,715,716,718,*range(719,755)]:
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in range(800,840):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
v[819]=v[819].replace("play-pluginet","play-insticksmodulen")
v[825]=v[825].replace("kategorier, copyleft","kategorier: copyleft")
v[832]=p[832].msgid.replace("Currently, the following URL schemes are allowed for","Följande URL-scheman är för närvarande tillåtna för").replace(" links:","-länkar:").replace(" and "," och ")
v[600]=v[600].replace("_versionName_",chr(96)+"versionName"+chr(96))
v[631]=v[631].replace("En punkt betyder","Tecknet "+chr(96)+"."+chr(96)+" betyder")
v[738]=v[738].replace("personer som du tycker annorlunda än eller har svårt att samarbeta med","personer som du är oenig med eller har svårt att samarbeta med")
v[408]=v[408].replace("som kommandot genererar","som "+chr(96)+"fdroid checkupdates"+chr(96)+" genererar")
for i in range(880,920):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in range(920,960):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in range(960,1000):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
v[1003]=p[1003].msgid.replace("F-Droid related feeds","Flöden med anknytning till F-Droid").replace("News and Reviews","Nyheter och recensioner").replace("Latest Builds","Senaste byggen")
for i in range(1000,1040):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
v[1045]=v[1045].rstrip(".")+":"
v[1051]=v[1051].replace("F-Droid privileged extension","F-Droids privilegierade tillägg")
for i in [1056,1057,1058,1059]:
 tick=chr(96)
 pos=v[i].index(tick)
 v[i]=v[i][:pos].rstrip()+" "+v[i][pos:]
v[1068]=v[1068].replace("alltså hämta och installera appar","hämta och installera appar")
v[1072]=v[1072].rstrip()+":"
for i in range(1080,1120):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1080,1082,1090,1114]:
 v[i]=v[i].rstrip().rstrip(". ")+":"+chr(10)*(len(p[i].msgid)-len(p[i].msgid.rstrip(chr(10))))
v[1106]=v[1106].replace("Ange versionName","Ange "+chr(96)+"versionName"+chr(96))
v[1115]=v[1115].replace("> Ärenden",">. Ärenden")
for i in range(1120,1160):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1125,1127,1129,1135,1140,1144,1146,1151,1157]:
 if p[i].msgid.endswith(":"): v[i]=v[i].rstrip().rstrip(". ")+":"+chr(10)*(len(p[i].msgid)-len(p[i].msgid.rstrip(chr(10))))
for i in range(1160,1200):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1170,1195]:
 v[i]=v[i].rstrip().rstrip(". ")+":"+chr(10)*(len(p[i].msgid)-len(p[i].msgid.rstrip(chr(10))))
for i in range(1200,1240):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1205,1208,1229,1238]:
 if p[i].msgid.rstrip().endswith(":"): v[i]=v[i].rstrip().rstrip(". ")+":"+chr(10)*(len(p[i].msgid)-len(p[i].msgid.rstrip(chr(10))))
for i in range(1240,1280):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in range(1280,1320):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1294,1306,1316]:
 if p[i].msgid.endswith(":"): v[i]=v[i].rstrip(". ")+":"
for i in range(1320,1360):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1327,1329,1349]:
 v[i]=v[i].rstrip(". ")+":"
for i in range(1360,1400):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
# Preserve the source's line-break count for gettext validation.
words=v[1384].split()
n=len(p[1384].msgid.splitlines())
lines=[]
for j in range(n):
 take=(len(words)+n-j-1)//(n-j)
 lines.append(" ".join(words[:take]));words=words[take:]
v[1384]=chr(10).join(lines)+chr(10)
for i in range(1400,1440):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in range(1440,1480):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1449,1458,1464]:
 v[i]=v[i].rstrip(". ")+":"
for i in range(1480,1520):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1482,1489,1491,1496,1504,1506,1511,1515]:
 if p[i].msgid.rstrip().endswith(":"): v[i]=v[i].rstrip().rstrip(". ")+":"
v[1491]=v[1491].rstrip().replace(" i byggreceptet och "," i byggreceptet"+chr(10)+"och ").replace(". Det kanske",". "+chr(10)+"Det kanske")+chr(10)
for i in range(1520,1560):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1534,1539,1556]:
 if p[i].msgid.rstrip().endswith(":"): v[i]=v[i].rstrip(". ")+":"
for i in range(1560,1600):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1568,1571,1573,1584]:
 tick=chr(96)
 words=re.findall(tick+"[^"+tick+"]*"+tick+r"|\S+",v[i])
 n=len(p[i].msgid.splitlines())
 lines=[]
 for j in range(n):
  take=(len(words)+n-j-1)//(n-j)
  lines.append(" ".join(words[:take]));words=words[take:]
 v[i]=chr(10).join(lines)+chr(10)
for i in range(1600,1640):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1619,1624,1633]:
 v[i]=v[i].rstrip(". ")+":"
for i in range(1640,1680):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1657,1675]:
 v[i]=v[i].rstrip().rstrip(". ")+":"
for i in range(1680,1720):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1680,1713]:
 v[i]=v[i].rstrip(". ")+":"
# Match the source line breaks in the security model introduction.
parts=v[1695].split()
n=len(p[1695].msgid.splitlines())
tick=chr(96)
import re
parts=re.findall(r"\[[^]]+\]\([^)]*\)|\S+",v[1695])
lines=[]
for j in range(n):
 take=(len(parts)+n-j-1)//(n-j)
 lines.append(" ".join(parts[:take]));parts=parts[take:]
v[1695]=chr(10).join(lines)+chr(10)
for i in range(1720,1760):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in range(1760,1800):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1760,1769,1773,1774,1776,1778,1783,1792,1798]:
 if p[i].msgid.rstrip().endswith(":"): v[i]=v[i].rstrip(". ")+":"
for i in range(1800,1840):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in [1811,1818,1829,1835]:
 if p[i].msgid.rstrip().endswith(":"): v[i]=v[i].rstrip(". ")+":"
for i in range(1840,1880):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
# Preserve source line counts without splitting code spans or links.
for i in [1863,1877]:
 tick=chr(96)
 words=re.findall(r"\[[^]]+\]\([^)]*\)|"+tick+"[^"+tick+"]*"+tick+r"|\S+",v[i])
 n=len(p[i].msgid.splitlines())
 lines=[]
 for j in range(n):
  take=(len(words)+n-j-1)//(n-j)
  lines.append(" ".join(words[:take]));words=words[take:]
 v[i]=chr(10).join(lines)+chr(10)
for i in range(1880,1920):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
for i in range(1920,2039):
 src=p[i].msgid
 v[i]=v[i].rstrip()+chr(10)*(len(src)-len(src.rstrip(chr(10))))
# Remove spaces accidentally inserted before punctuation following inline code.
tick=chr(96)
for i in [1571,1573]:
 v[i]=re.sub(tick+r" +([,.:;!?])",lambda m:tick+m.group(1),v[i])
assert set(range(2039))==set(v),(set(range(2039))-set(v),set(v)-set(range(2039)))
for i,e in enumerate(p):
 if i in v:
  s=v[i].rstrip()+ ('\n' if e.msgid.endswith('\n') else '')
  e.msgstr=s
  e.flags=[x for x in e.flags if x!='fuzzy']
p.metadata.update({'Language':'sv','Language-Team':'Swedish','Plural-Forms':'nplurals=2; plural=(n != 1);','Content-Type':'text/plain; charset=UTF-8'})
p.save('website-docs-sv-part45.po')
t='\n'.join(v[i] for i in sorted(v))
Path('website-docs-part45-text.txt').write_text(t)
cmds={'msgfmt':['msgfmt','--check-format','-o','/dev/null','website-docs-sv-part45.po'],'lint':['l10n-lint','--format','json','website-docs-sv-part45.po'],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file','website-docs-part45-text.txt'],'svengelska':['svlang','--json','svengelska','--file','website-docs-part45-text.txt']}
res={}
for k,c in cmds.items():
 r=subprocess.run(c,input=t if k=='hunspell' else None,text=True,capture_output=True,timeout=120)
 Path('website-docs-part45-'+k+'.out').write_text(r.stdout)
 Path('website-docs-part45-'+k+'.err').write_text(r.stderr)
 res[k]=r.returncode
Path('website-docs-part45-checks.json').write_text(json.dumps({'total':len(p),'translated':len(p.translated_entries()),'checks':res},indent=2))
print(res)
