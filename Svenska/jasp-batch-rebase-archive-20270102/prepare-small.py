import pathlib,polib,json
o=pathlib.Path(__file__).parent
rows={
'summary-r':('jaspsummarystatistics-r',{
'Proportion':'Andel','Proportions tested against value: %s.':'Andelar som testas mot värdet: %s.',
'For all tests, the alternative hypothesis specifies that the proportion is greater than %s.':'För alla test anger alternativhypotesen att andelen är större än %s.',
'For all tests, the alternative hypothesis specifies that the proportion is less than %s.':'För alla test anger alternativhypotesen att andelen är mindre än %s.',
'Cannot test the hypothesis that the test value is greater than 1.':'Det går inte att testa hypotesen att testvärdet är större än 1.',
'Cannot test the hypothesis that the test value is less than 0.':'Det går inte att testa hypotesen att testvärdet är mindre än 0.',
'Inferential Plots':'Inferensdiagram'}),
'bfpack-r':('jaspbfpack-r',{'H':'H','Posterior Probabilities':'Posteriora sannolikheter'}),
'bain-r':('jaspbain-r',{'Posterior probability':'Posterior sannolikhet','%.0f%% Credible Interval':'%.0f%% trovärdighetsintervall','Posterior Probabilities':'Posteriora sannolikheter','Plotting not possible: %1$s':'Det gick inte att rita diagrammet: %1$s','Descriptives Plot':'Deskriptivt diagram','H':'H'})
}
allf=polib.POFile();allf.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
texts=[]
for name,(component,m) in rows.items():
 p=polib.pofile(str(o/(component+'-live.po')));f=polib.POFile();f.metadata=p.metadata.copy();changes=[]
 for e in p.untranslated_entries():
  assert not e.msgid_plural
  t=m[e.msgid];e.msgstr=t
  f.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags[:]))
  allf.append(polib.POEntry(msgctxt=name+':'+(e.msgctxt or ''),msgid=e.msgid,msgstr=t))
  changes.append(dict(context=e.msgctxt,source=e.msgid,target=t));texts.append(t)
 p.save(str(o/(name+'-candidate.po')));f.save(str(o/(name+'-focused.po')))
 (o/(name+'-changes.json')).write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
allf.save(str(o/'small-focused.po'));(o/'small-text.txt').write_text('\n'.join(texts)+'\n')
