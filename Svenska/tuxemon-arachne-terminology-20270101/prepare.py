from pathlib import Path
import polib,json
r=Path(__file__).parent
base=r.parent/'tuxemon-dialogue-followup-20270101/delivery/mods/tuxemon/l18n/sv_SE/LC_MESSAGES/base.po'
p=polib.pofile(str(base))
en=polib.pofile(str(r.parent/'tuxemon-sv-current/base.en.po'),check_for_duplicates=False)
sources={e.msgid:e.msgstr for e in reversed(en)}
edits={
1:'Nash: Extrembojorna är vårt säkraste inneslutningssystem hittills.\nMed de här bojorna kan inte ens den starkaste Tuxemon ta sig ur inneslutningsenheten.',
2:'Reese: Bra. Vi har inte råd med fler rymningar, inte när sjukdomsutbrottet håller på att gå över styr.\nDe här bojorna måste vara så effektiva som du påstår.',
3:'Nash: Det garanterar jag. Materialet och konstruktionen är ogenomträngliga.\nSå länge vi håller våra Tuxemon ordentligt fastkedjade i extrembojorna sprider sig inte sjukdomen.',
4:'Arachne: Vad har vi här? Det där ser ut att vara en riktigt fin uppsättning bojor, eller hur?',
6:'Arachne: Jag är här för att befria dig från dina fina extrembojor. De blir ett fint tillskott till min samling.',
7:'Reese: Stanna där! De där bojorna är avgörande för att begränsa utbrottet bland Tuxemon.\nDu har ingen aning om vilken skada du kan orsaka om du tar dem.',
8:'Arachne: Åh, jag tror att jag har en rätt god uppfattning. Och jag bryr mig inte det minsta om ert lilla Tuxemonproblem. De här bojorna är mina nu.',
9:'Nash: Nej, kom tillbaka! Vi får inte låta bojorna hamna i fel händer!',
10:'Reese: Det här är en katastrof. Utan extrembojorna är inneslutningsenheten värdelös.\nTuxemon kan bryta sig loss när som helst!',
}
changes=[];f=polib.POFile();f.metadata=p.metadata
for n,v in edits.items():
 k='spyder_scoop_arachne_flashback'+str(n);e=p.find(k)
 assert e and e.msgstr!=v and k in sources
 changes.append({'key':k,'source':sources[k],'before':e.msgstr,'after':v})
 e.msgstr=v
 f.append(polib.POEntry(msgctxt=k,msgid=sources[k],msgstr=v))
out=r/'delivery/mods/tuxemon/l18n/sv_SE/LC_MESSAGES/base.po'
out.parent.mkdir(parents=True,exist_ok=True)
p.save(str(out));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
