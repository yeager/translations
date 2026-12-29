import pathlib,polib
P=pathlib.Path
src=polib.pofile('live-sources/pokemon-studio/pokemon-studio/source.po')
fix={
'jam_same_condition':'Sänker uppvisningspoängen för samma kategori',
'raise_condition':'Höjer självförtroendet',
'lower_others_condition':'Sänker andras självförtroende',
'bonus_same_condition_previous':'Bonus för samma kategori',
'bonus_raised_condition':'Bonus vid höjt självförtroende',
'jam_same_condition_tooltip':'Sänker uppvisningspoängen för Pokémon som använde en attack i samma kategori med attackens störningsvärde.',
'always_exciting_tooltip':'Spänningen ökar alltid, oavsett attackens eller tävlingens kategori.',
'can_reset_excitement_tooltip':'Om attackens kategori inte matchar tävlingens återställs spänningen.',
'bonus_same_condition_previous_tooltip':'Ger 4 i uppvisningsbonus om attacken har samma kategori som föregående Pokémons attack.',
'item_category_description_heal':'Läkande föremål återställer Pokémons hälsa eller botar statustillstånd.',
'executable_info_windows':'Den skapade körbara filen kan bara köras på Windows 10 och Windows 11',
'executable_info_linux':'Den skapade körbara filen kan bara köras på Linux',
'executable_info_darwin':'Den skapade körbara filen kan bara köras på macOS'
}
by={e.msgctxt:i for i,e in enumerate(src)}
assert set(fix)<=set(by)
byidx={by[k]:v for k,v in fix.items()}
p=P('pokemon-manual.tsv');lines=[]
for line in p.read_text().splitlines():
 i,t=line.split('|',1);i=int(i)
 if i in byidx:t=byidx[i]
 lines.append(str(i)+'|'+t)
p.write_text('\n'.join(lines)+'\n')
print('Ändrade',len(byidx))
