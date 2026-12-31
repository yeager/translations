import polib
p={e.msgid:e.msgstr for e in polib.pofile('catalog.po')}
checks={'Analys':['scope','tm_scope','tm_scope_description','spyder_dojo_ares2'],
        'Solsyntes':['solar_synthesis','tm_solar_synthesis','tm_solar_synthesis_description']}
for term,keys in checks.items():
 for key in keys: assert term in p[key],(key,term)
print('Technique terminology consistent across',sum(map(len,checks.values())),'entries')
