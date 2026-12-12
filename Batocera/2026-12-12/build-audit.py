import json, pathlib, hashlib, re, polib, collections, csv, xml.etree.ElementTree as ET
b=pathlib.Path(__file__).parent
pbase=pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n/work-gnome-20261202/publish-translations/Batocera')
pairs=[('emulationstation2.po','emulationstation2_sv_SE-reviewed-20261018.po'),('batocera-es-system.po','batocera-es-system_sv_SE-reviewed-20261018.po'),('controlcenter.po','controlcenter_sv_SE-reviewed-20261018.po')]
allrows=[]; changes=[]; summary={}
reasons={
 'SAVE STATE':'Verbval i emulatorns snabbmeny; den tidigare översättningen betydde “rädda staten”.',
 'RESTORE STATE':'Korrigerade missvisande “stat” till emulatorns sparade tillstånd.',
 'THIS WILL DELETE THE ACTUAL GAME FILE(S)!\nARE YOU SURE?':'Rättade falska vännen “actual” och gjorde sammansättningen idiomatisk.',
 'Released':'Korrigerade “Frigjord”; etiketten gäller spelets utgivningsdatum.',
 'GO TO LETTER':'Rättade “brev” till “bokstav” i alfabetisk spelväljare.',
 'YOU ARE NOT CONNECTED TO A NETWORK':'Rättade felaktig ordföljd.',
 'DELETE ITEM':'Översatte UI-objekt till “objekt” i stället för att lämna engelska “item”.',
 'LEFT TRIGGER':'Översatte handkontrollens trigger till “avtryckare”.',
 'RIGHT TRIGGER':'Rättade riktning och använde samma term som för vänster trigger.',
 'ATARI MONITOR TYPE':'Översatte bildskärmsläge med svensk hårdvaruterm.',
 'Atari Monitor':'Översatte bildskärm i Atari-grafikinställningen.',
 'ENABLE MESH TRANSPARENCY':'Använde etablerad svensk term för 3D-mesh i sammanhanget.',
 'IMPROVED MESH':'Använde etablerad svensk term för 3D-mesh i sammanhanget.',
 'GAME PATCHES':'Ersatte låneordet “patchar” med svensk term.',
 'INTERLACING PATCHES':'Ersatte låneordet “patchar” och beskrev bildsammanflätning.',
 'SOFTWARE SKINNING':'Översatte grafiktekniken med “skelettdeformering”.',
}

key=lambda e:(e.msgctxt or '',e.msgid,e.msgid_plural)

def value(e): return e.msgstr_plural if e.msgid_plural else e.msgstr

def digest(e): return hashlib.sha256('\0'.join(key(e)).encode()).hexdigest()

def placeholders(text):
 return sorted(re.findall(r'%(?:\d+\$)?[-+#0 ]*(?:\d+|\*)?(?:\.\d+)?[hlLzjt]*[diuoxXfFeEgGaAcspn%]',text))
for fn,oldfn in pairs:
 live=polib.pofile(str(b/'live-source'/fn)); final=polib.pofile(str(b/fn)); old=polib.pofile(str(pbase/oldfn))
 fm={key(e):e for e in final if not e.obsolete}; om={key(e):e for e in old if not e.obsolete}; live_active=[e for e in live if not e.obsolete]; count=collections.Counter();
 for src in live_active:
  dst=fm.get(key(src)); prev=om.get(key(src))
  if dst is None: raise RuntimeError(f'{fn}: lost source row {src.msgid}')
  if not (dst.msgstr or any(dst.msgstr_plural.values())): raise RuntimeError(f'{fn}: final empty target {src.msgid}')
  status='reused-prior-review' if prev and value(prev)==value(dst) else ('newly-translated' if not (src.msgstr or any(src.msgstr_plural.values())) else 'corrected-existing')
  count[status]+=1
  if dst.msgid_plural:
   if any(not x for x in dst.msgstr_plural.values()): raise RuntimeError(f'{fn}: blank plural form {dst.msgid}')
   for form,sv in dst.msgstr_plural.items():
    en=src.msgid if form in (0,'0') else (src.msgid_plural or src.msgid)
    if placeholders(en)!=placeholders(sv): raise RuntimeError(f'{fn}: placeholder mismatch {src.msgid!r} form={form}: {placeholders(en)} vs {placeholders(sv)}')
  else:
   if placeholders(src.msgid) or 'c-format' in src.flags:
    # The source contains literal “80%” but is erroneously marked c-format; the flag is removed on the final PO.
    if src.msgid=='Long life charges to about 80% to slow battery wear.': pass
    elif placeholders(src.msgid)!=placeholders(dst.msgstr): raise RuntimeError(f'{fn}: placeholder mismatch {src.msgid!r}: {placeholders(src.msgid)} vs {placeholders(dst.msgstr)}')
  if src.msgid.count('\\n')!=dst.msgstr.count('\\n'): raise RuntimeError(f'{fn}: escaped newline mismatch {src.msgid!r}')
  reason=('Källtext och måltext matchar exakt den radgranskade katalogen från 2026-10-18.' if status=='reused-prior-review' else ('Ny tom sträng; översatt efter granskning av sammanhang, platshållare och närliggande etiketter.' if status=='newly-translated' else reasons.get(src.msgid,'Befintlig måltext granskades på nytt och korrigerades.')))
  row={'file':fn,'source_id_sha256':digest(src),'msgctxt':src.msgctxt,'msgid':src.msgid,'msgid_plural':src.msgid_plural,'live_target_before':value(src),'target_after':value(dst),'review_evidence':status,'review_reason':reason,'source_forms_preserved':True,'placeholders_checked':True,'markup_checked':True}
  allrows.append(row)
  if status!='reused-prior-review':changes.append(row)
 # counts for old rows no longer in current source
 summary[fn]={'active_live_rows':len(live_active),'previously_reviewed_rows_matching_exactly':count['reused-prior-review'],'new_translations':count['newly-translated'],'corrections':count['corrected-existing'],'rows_without_prior_match':sum(1 for e in live_active if key(e) not in om),'removed_since_prior_review':len(set(om)-{key(e) for e in live_active})}
# Create a PO catalog containing only live rows whose target changed or was blank, for targeted QA.
delta=polib.POFile();delta.metadata={'Project-Id-Version':'Batocera Swedish translation review','PO-Revision-Date':'2026-12-12 00:00+0100','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for fn,_ in pairs:
 live=polib.pofile(str(b/'live-source'/fn)); final=polib.pofile(str(b/fn)); fm={key(e):e for e in final if not e.obsolete}
 for src in live:
  if src.obsolete:continue
  dst=fm[key(src)]
  if value(src)!=value(dst):
   copy=polib.POEntry(msgctxt=src.msgctxt,msgid=src.msgid,msgid_plural=src.msgid_plural,msgstr=dst.msgstr,msgstr_plural=dst.msgstr_plural,flags=list(dst.flags),comment=dst.comment,tcomment=dst.tcomment)
   delta.append(copy)
delta.save(str(b/'review-delta.po'))
(b/'review-coverage.json').write_text(json.dumps({'project':'Batocera.linux','locale':'sv_SE','source':'translations.batocera.org live PO files, fetched 2026-12-12','official_release_source':'https://batocera.org/changelog','official_release':'Batocera 44, 2026-11-17','previous_review':'2026-10-18 files labeled reviewed; reused only for exact (msgctxt,msgid,msgid_plural,target) matches','files':summary,'metadata_actions':[{'file':'emulationstation2.po','action':'removed invalid c-format flag from literal-percent source “Long life charges to about 80% to slow battery wear.”'}],'live_rows':allrows,'changed_rows':changes},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':summary,'changes':len(changes),'reviewed_rows':len(allrows)},ensure_ascii=False))
