from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-340-389-20261231/website-posts.sv.po'))
rules={416: [('stödet för [vitmärkning]', 'stödet för [egna varumärken]')], 418: [('Bilderna från', 'Presentationsbilderna från')], 424: [('fortlöpande inläsning av kontakter och fjärrsökning', 'fortlöpande inläsning av kontakter och sökresultat från fjärrservrar')], 427: [('växla mellan aktiviteter', 'växla mellan appens vyer')], 437: [('Unobtanium', 'Unobtainium')], 440: [('Android-gränssnitt för PSLab-hårdvara', 'Pocket Science Lab, ett Android-gränssnitt för PSLab-hårdvara')], 441: [('Google Play Butik', 'Google Play Butik')], 452: [('vitmärkta klienten', 'klienten med stöd för egna varumärken'), ('avinstallerade appar', 'avinstallerade appar på nytt')], 453: [('Inga nyheter. (Och det är goda nyheter.)', 'Inga nyheter. (Och inga nyheter är goda nyheter.)')], 482: [('Startprogrammet och startskärmen', 'Startprogrammet')]}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(390,500)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
