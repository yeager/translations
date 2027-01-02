from pathlib import Path
import polib,json
p=Path(__file__).parent
translations={
'jaspmixedmodels-r':{'III':'III','Std. Deviation':'Standardavvikelse','Fit Statistics':'Anpassningsmått','WAIC':'WAIC','Model summary':'Modellsammanfattning','ESS (bulk)':'Effektiv stickprovsstorlek (mitt) ', 'ESS (tail)':'Effektiv stickprovsstorlek (svansar)','Bernoulli':'Bernoulli'},
'jaspprophet-r':{'ESS (bulk)':'Effektiv stickprovsstorlek (mitt)','ESS (tail)':'Effektiv stickprovsstorlek (svansar)','Horizon':'Prognoshorisont','Performance Plots':'Prestandadiagram','Offset':'Förskjutning'},
'jasptestmodule-r':{'Formula for %s':'Formel för %s','Under %s, we have %s where %s':'Under %s har vi %s där %s','Summary for %s':'Sammanfattning för %s','Parameter':'Parameter','Posterior expectation for parameter %s is computed as %s':'Väntevärdet i posteriorfördelningen för parametern %s beräknas som %s','<i>Something is written to a R source</i>':'<i>Något skrivs till en R-källfil</i>','<i>Nothing special</i>':'<i>Inget särskilt</i>'}}
changes={}
for c,m in translations.items():
 po=polib.pofile(str(p/(c+'-live.po'))); focus=polib.POFile();focus.metadata=po.metadata.copy();out=[]
 for e in po.untranslated_entries():
  assert not e.msgid_plural and e.msgid in m,(c,e.msgid)
  e.msgstr=m[e.msgid].strip();focus.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt));out.append({'context':e.msgctxt,'source':e.msgid,'target':e.msgstr})
 assert len(out)==len(m)
 po.save(str(p/(c+'-candidate.po')));focus.save(str(p/(c+'-focused.po')));changes[c]=out
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print({c:len(v) for c,v in changes.items()})
