from pathlib import Path
import polib,xml.etree.ElementTree as ET
base=polib.pofile('R-source.pot')
pr=polib.pofile('pr-extract/R-source.pot')
key=lambda e:(e.msgid,e.msgid_plural)
old={key(e) for e in base}
r={
'Days between events':'Dagar mellan händelser',
'Hours between events':'Timmar mellan händelser',
'Minutes between events':'Minuter mellan händelser',
'Opportunities between events':'Möjligheter mellan händelser',
'Within Appraisers':'Inom bedömare',
'Each Appraiser vs Standard':'Varje bedömare mot standarden',
'Slope':'Lutning',
'Average':'Medelvärde',
'%g%%':'%g%%',
'Percent measurement system variation of the process variation':'Mätsystemets variation i procent av processvariationen',
'%.2f%%':'%.2f%%',
'Percent measurement system variation of the tolerance':'Mätsystemets variation i procent av toleransen',
'Measurements':'Mätningar',
'Observed':'Observerat',
'Expected total':'Förväntat totalt',
'Expected within':'Förväntat inom',
'Autocorrelation function':'Autokorrelationsfunktion',
'Removed %i subgroup that was not assigned to any stage.<br>':('Tog bort %i undergrupp som inte hade tilldelats något steg.<br>','Tog bort %i undergrupper som inte hade tilldelats något steg.<br>'),
'Removed %i observation that was not assigned to any stage.<br>':('Tog bort %i observation som inte hade tilldelats något steg.<br>','Tog bort %i observationer som inte hade tilldelats något steg.<br>'),
}
meta={'Project-Id-Version':'jaspQualityControl PR 683','PO-Revision-Date':'2027-01-01 00:00+0100','Last-Translator':'Swedish localization','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
out=polib.POFile();out.metadata=meta
for e in pr:
 if key(e) in old:continue
 t=r.pop(e.msgid)
 if e.msgid_plural:
  assert isinstance(t,tuple)
  n=polib.POEntry(msgid=e.msgid,msgid_plural=e.msgid_plural,msgstr_plural={0:t[0],1:t[1]})
 else:n=polib.POEntry(msgid=e.msgid,msgstr=t)
 out.append(n)
assert not r
out.save('R-added-sv.po')
qbase={m.findtext('source') for m in ET.parse('QML-source.ts').findall('.//message')}
qt=polib.POFile();qt.metadata=meta
qt.metadata=dict(meta,**{'X-Qt-Contexts':'true'})
seen=set()
for c in ET.parse('pr-extract/QML-source.ts').findall('.//context'):
 for m in c.findall('message'):
  s=m.findtext('source')
  if s in qbase:continue
  if s.startswith('the data is transformed'):
   t=r'transformeringen använder ekvationen $y = (x+%1text{shift})^%1lambda$ om $%1lambda > 0$, $y = -(x+%1text{shift})^%1lambda$ om $%1lambda < 0$ (minustecknet bevarar ordningen för data och specifikationsgränserna), annars $y = %1ln(x + %1text{shift})$. Alla mätningar måste uppfylla $x + %1text{shift} > 0$, annars stoppas analysen. Öka förskjutningen eller använd Yeo-Johnson- eller Johnson-transformeringen.'
  elif s.startswith('if enabled, the Box-Cox'):
   t=r'om alternativet är aktiverat inkluderar Box-Cox-transformeringen justeringstermen $y = %1frac{(x+%1text{shift})^%1lambda-1}{%1lambda}$.'
  elif s=='Grouping method':t='Grupperingsmetod'
  else:raise ValueError(s)
  assert s.count('%1')==t.count('%1'),s
  qt.append(polib.POEntry(msgctxt=c.findtext('name')+'|'+(m.findtext('comment') or ''),msgid=s,msgstr=t))
  seen.add(s)
assert len(seen)==3
qt.save('QML-added-sv.po')
p=polib.POFile();p.metadata=meta
for e in out:e.msgctxt='R';p.append(e)
for e in qt:e.msgctxt='Qt|'+e.msgctxt;p.append(e)
p.save('catalog.po')
Path('text.txt').write_text('\n'.join(e.msgstr or '\n'.join(e.msgstr_plural.values()) for e in p)+'\n')
print('R',len(out),'Qt',len(qt))
