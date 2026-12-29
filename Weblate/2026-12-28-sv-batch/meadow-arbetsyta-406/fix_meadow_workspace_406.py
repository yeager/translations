import polib
p=polib.pofile('meadow-format-checked-fuzzy.po')
fix={
'1129':'En liten arbetsyta behöver inte några.',
'1344':'Logga in med fingeravtryck, ansiktsigenkänning eller enhetens PIN-kod i stället för en kod via e-post. En passnyckel fungerar på alla arbetsytor på den här servern.',
'1441':'Det begär ingen åtkomst till arbetsytans data.',
'1655':'arbetsyteinställning',
'1656':'{count, plural, one {# arbetsyteinställning} other {# arbetsyteinställningar}}',
'1746':'{count, plural, one {Läste arbetsytan och uppdaterade förslaget i # steg} other {Läste arbetsytan och uppdaterade förslaget i # steg}}',
'1828':'Fälten sparas på servern. Logga in på en arbetsyta för att ändra dem.',
'2032':'Åtgärden behövde granskas eller stod i konflikt med en annan ändring och tillämpades därför inte.',
'2172':'Ställ in din arbetsyta',
'2173':'Vad kallar du den här arbetsytan?'
}
for e in p:
 if e.msgctxt in fix:e.msgstr=fix.pop(e.msgctxt)
assert not fix
p.save('meadow-format-checked-fuzzy.po')
