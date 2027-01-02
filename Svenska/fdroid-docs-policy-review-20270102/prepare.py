from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
653:[('vare sig _index-v1.json_ eller _.yml_-metadatafiler','varken i _index-v1.json_ eller i _.yml_-metadatafiler')],
708:[('Stegen ovan beskriver hur (l1) konfigureras och _makebuildserver_ konfigurerar (l2).','Stegen ovan beskriver hur du konfigurerar (l1). _makebuildserver_ konfigurerar (l2).')],
711:[('nästling','nästlad virtualisering')],
713:[('Om den inte är aktiverad kan du slå på den genom att köra:','Om nästlad virtualisering inte är aktiverad kan du aktivera den genom att köra:')],
741:[('inte har engelska som modersmål eller kan ha olika kulturell bakgrund','inte har engelska som modersmål och att de kan ha olika kulturell bakgrund')],
759:[('kan äventyra, eller förefalla äventyra, personens ansvar att agera i organisationens bästa intresse','kan äventyra personens förmåga att fullgöra sitt ansvar att agera i organisationens bästa intresse, eller ge intryck av att göra det')],
777:[('Om en medlem behöver avlägsnas','Om en medlem behöver uteslutas')],
779:[('använder som standard offentliga diskussioner och offentligt tillgänglig dokumentation','väljer i första hand offentliga diskussioner och offentlig dokumentation')],
785:[('Sammanslagningsförfrågningar från underhållare som inte godkänts av andra medlemmar','Underhållares sammanslagningsbegäranden som inte har godkänts av andra medlemmar')],
786:[('Åtgärder eller uttalanden som företräder F-Droid utanför dess kärnuppdrag','Åtgärder eller uttalanden där man företräder F-Droid utanför dess kärnuppdrag')],
792:[('Centrala bidragsgivare, de med Reporter-status, underhållare och styrelsen bör försöka lösa frågor i GitLab-kommentarer, gemensamma dokument eller möten efter behov.','Centrala bidragsgivare (de med Reporter-status), underhållare och styrelsen bör vid behov försöka lösa frågor i GitLab-kommentarer, gemensamma dokument eller på möten.')],
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
