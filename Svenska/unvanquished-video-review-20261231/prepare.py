import pathlib,polib,json,hashlib
r=pathlib.Path(__file__).parent
raw=(r/'original.po').read_bytes()
p=polib.pofile(raw.decode())
fix={
'World brightness level.':'Ljusstyrka i spelvärlden.',
'Ugly method for increasing brightness.':'En ful metod för att öka ljusstyrkan.',
'Screen space ambient occlusion (SSAO)':'Omgivningsocklusion i skärmutrymmet (SSAO)',
'Compiling GLSL shaders (please be patient)…':'Kompilerar GLSL-skuggningsprogram (vänta en stund)…',
'Use bindless textures if possible':'Använd bindningsfria texturer om möjligt',
'Use bindless textures if supported by hardware/driver. This might improve performance.':'Använd bindningsfria texturer om maskinvaran och drivrutinen stöder det. Det kan förbättra prestandan.',
'Light direction based on baked textures.':'Ljusriktningen baseras på förberäknade texturer.',
'No smaller than screen':'Inte mindre än bildskärmen',
'No larger than screen':'Inte större än bildskärmen',
}
changes=[]
for s,t in fix.items():
 es=[e for e in p if not e.obsolete and e.msgid==s]
 assert len(es)==1,(s,len(es))
 e=es[0]
 if e.msgstr==t:continue
 assert 'fuzzy' not in e.flags
 changes.append(dict(source=s,before=e.msgstr,after=t));e.msgstr=t
p.save(str(r/'submitted.po'))
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print(len(changes))
