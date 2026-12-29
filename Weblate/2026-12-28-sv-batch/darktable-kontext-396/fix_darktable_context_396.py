import polib
p=polib.pofile('darktable-reviewed-context-388.po')
fix={
'this option allows to expand or collapse automatically the module when it is enabled or disabled.':'Det här alternativet fäller automatiskt ut eller ihop modulen när den aktiveras eller inaktiveras.',
'autosaving history has been disabled for this image because of a very large history or a slow drive being used':'Automatiskt sparande av historiken har stängts av för den här bilden eftersom historiken är mycket stor eller en långsam enhet används.',
'do a 1:1 copy of the selected files.\nthe global options below do not apply!':'Gör en 1:1-kopia av de valda filerna.\nDe globala alternativen nedan gäller inte.'
}
for e in p:
 if e.msgid in fix:e.msgstr=fix.pop(e.msgid)
assert not fix
p.save('darktable-context-396.po')
