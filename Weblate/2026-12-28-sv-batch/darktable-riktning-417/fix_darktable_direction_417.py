import polib,json
p=polib.pofile('darktable-context-416.po')
rules=[
 ('steepness of the b* curve in Lab','a*-kurvan','b*-kurvan'),
 ('strength of the effect','sluttningen påverkar effektens styrka','effektens styrka'),
 ('increase or decrease the sharpness of the highest frequencies.','minsta skärpan','minska skärpan'),
 ('increase or decrease the sharpness of the highest frequencies.','efter blomning','efter glödeffekten'),
 ("increase if magenta highlights don't get fully corrected\neach new iteration","magenta in blir","magenta inte blir"),
 ('define the variance threshold between edge amplification and penalty.','om du brus','om du ser brus'),
 ('desaturates the output of the module\nspecifically at extreme luminances.','skuggar','skuggor'),
 ('channel coefficients','kanal koefficienter','kanalkoefficienter'),
 ('slope of the linear part of the curve','sluttning','lutning'),
 ('slope of the linear part of the curve','påverkar med mellantonerna','påverkar främst mellantonerna'),
 ('equivalent to paper grade in analog.','likvärdigt analog papperskvalitet','motsvarar gradationen hos analogt fotopapper'),
]
log=[];d=polib.POFile();d.metadata=p.metadata.copy()
original={(e.msgctxt,e.msgid):e.msgstr for e in p}
for prefix,old,new in rules:
 matches=[e for e in p if e.msgid.startswith(prefix) and old in e.msgstr]
 assert len(matches)==1,(prefix,len(matches))
 e=matches[0];assert old in e.msgstr,(prefix,e.msgstr)
 before=e.msgstr;e.msgstr=e.msgstr.replace(old,new)
 log.append({'source':e.msgid,'before':before,'after':e.msgstr})
log=[]
for e in p:
 before=original[(e.msgctxt,e.msgid)]
 if before!=e.msgstr:
  log.append({'context':e.msgctxt,'source':e.msgid,'before':before,'after':e.msgstr})
  d.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr))
p.save('darktable-context-417.po');d.save('darktable-delta-417.po')
json.dump(log,open('darktable-semantic-417.json','w'),ensure_ascii=False,indent=2)
print('Ändringar',len(log),'unika poster',len(d))
