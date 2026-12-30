from pathlib import Path
import polib,csv,re,collections
r=Path(__file__).parent
p=polib.pofile('fdroid-pages-sv-review-20261230/_pages.sv.po')
changes=[]
fix={
9:'Vi har visat att appdistribution kan vara transparent, värna om integriteten och präglas av ansvarstagande. Det sätter en standard som utmanar resten av det mobila ekosystemet att bli bättre.',
33:lambda s:s.replace('det ”utrymme”','det Matrix-utrymme').replace('F-Droid-relaterade rum','rum som hör till F-Droid'),
36:lambda s:s.replace('Biboumi</a>-gateway','Biboumi</a>-gateway').replace('i din XMPP-klient <tt>','i din XMPP-klient. Använd <tt>'),
54:lambda s:s.replace('är det ett misstag','har vi gjort ett misstag').replace('Behåll sorteringen efter förnamn.','Sortera listan efter förnamn.'),
141:lambda s:s.replace('publicerade byggen','publicerade appversioner'),
156:lambda s:s.replace(' De olika kanaler',' – här beskrivs de olika kanaler'),
201:lambda s:s.replace('Donationerna används','Donationer används'),
216:'Vi stöder endast de betalningsmetoder som våra ekonomiska förvaltare erbjuder. Det är juridiskt registrerade organisationer som håller och förvaltar medel för F-Droid. Förvaltaren avgör vilka betalningsmetoder som är tillgängliga enligt nedan:',
246:lambda s:s.replace('vår appbutiksapp','vår appbutik').replace('ärendehanteraren','ärendehanteraren för F-Droid-klienten'),
252:'Om du har problem med serververktygen, till exempel när du bygger appar själv eller driver ett eget förråd, använder du [den här ärendehanteraren](https://gitlab.com/fdroid/fdroidserver/issues).',
261:lambda s:s.replace('information om paketen i appbutiken','paketens information för appbutiken'),
}
fix.update({
250:'Om du vill föreslå att en ny app tas med i appbutiken börjar du med att söka i ärendehanteraren för appdata. Kontrollera om appen har funnits där tidigare och tagits bort. För övriga förslag om paketering (RFP) kan du skapa ett ärende i [den här ärendehanteraren](https://gitlab.com/fdroid/rfp/-/issues/).',
260:lambda s:s.replace('nattliga byggen','nattbyggen'),
261:lambda s:s.replace('information om paketen i appbutiken','uppgifter om paketen för appbutiken'),
})
for i,v in fix.items():
 e=p[i]; old=e.msgstr; new=v(old) if callable(v) else v
 assert old!=new
 for pattern in [r'https?://[^\s"<>)]+' ,r'\{\{.*?\}\}',r'<[^>]+>']:
  assert collections.Counter(re.findall(pattern,old))==collections.Counter(re.findall(pattern,new)),(i,pattern)
 e.msgstr=new;changes.append((i,e.msgid,old,new))
p.save(str(r/'_pages.sv.po'))
with (r/'changes.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['entry','source','before','after']);w.writerows(changes)
q=polib.POFile();q.metadata=p.metadata
for i,*_ in changes:q.append(p[i])
q.save(str(r/'qa/delta.po'));(r/'qa/text.txt').write_text('\n'.join(e.msgstr for e in q))
print(len(p),'entries',len(changes),'changes')
