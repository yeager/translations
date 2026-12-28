import polib
p=polib.pofile('budget-current.po');out=polib.POFile();out.metadata=p.metadata
forms={
'Failed to delete %n transaction':('Det gick inte att ta bort %n transaktion','Det gick inte att ta bort %n transaktioner'),
'Failed to reconcile %n transaction':('Det gick inte att stämma av %n transaktion','Det gick inte att stämma av %n transaktioner'),
'Failed to unreconcile %n transaction':('Det gick inte att ångra avstämningen av %n transaktion','Det gick inte att ångra avstämningen av %n transaktioner'),
'Failed to update %n transaction':('Det gick inte att uppdatera %n transaktion','Det gick inte att uppdatera %n transaktioner'),
'Failed to update tags on %n transaction':('Det gick inte att uppdatera etiketter på %n transaktion','Det gick inte att uppdatera etiketter på %n transaktioner')}
for e in p:
 if e.msgid in forms:
  a,b=forms[e.msgid];out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgid_plural=e.msgid_plural,msgstr_plural={0:a,1:b}))
out.save('budget-failed-plural.po')
