import json
from pathlib import Path
import polib

D = Path('translations/Transifex/2026-12-16/django-core')
rows = json.loads((D / 'current-rows.json').read_text())
fixes = {
    49: ('Appen "%s" kunde inte hittas.', 'Appen ”%s” kunde inte hittas.', 'Byter engelska raka citattecken mot svenska citattecken.'),
    134: (' På %(filter_title)s ', ' Efter %(filter_title)s ', 'Filterrubriken anger vilket fält urvalet görs efter; ”efter” är idiomatiskt här.'),
    146: ('Växla navigering', 'Visa eller dölj navigeringsmenyn', 'Tillgängligt namn för knappen som visar eller döljer administrationssidans navigeringsmeny.'),
    169: ('Lägg till %(model)s', 'Lägg till ytterligare ett objekt av typen %(model)s', 'Den befintliga översättningen utelämnade betydelsen ”another”; neutralt uttryck fungerar oavsett modellnamnets grammatiska genus.'),
    219: ('Modeller beskriver alla objekt i systemet och deras tillhörande fält. Varje modell har en lista med fält som kan användas som mallvariabler.', 'Modeller beskriver alla objekt i systemet och deras tillhörande fält. Varje modell har en lista med fält som kan användas som mallvariabler', 'Tar bort slutpunkt eftersom källsträngen saknar meningsavslutande skiljetecken.'),
    260: ('\nVyfunktion: <code>%(full_name)s</code>. Namn: <code>%(url_name)s</code>.\n', '\n    Vyfunktion: <code>%(full_name)s</code>. Namn: <code>%(url_name)s</code>.\n', 'Bevarar källsträngens indrag efter inledande radbrytning.'),
    271: ('%s verkar inte vara ett urlpattern-objekt.', '%s verkar inte vara ett URL-mönsterobjekt', 'Översätter beskrivningen av Django-objekttypen till svensk GIS/URL-terminologi och tar bort en slutpunkt som saknas i källan.'),
    291: ('Kl. 06.00', 'Kl. 06.00', 'Behålls: svensk tidsnotation lokaliserar källans engelska a.m.-förkortning.'),
    293: ('18:00', 'Kl. 18.00', 'Gör tidsnotationen konsekvent med motsvarande morgontid och svensk tidsformatering.'),
    375: ('Ange samma lösenord som tidigare som verifiering.', 'Ange samma lösenord igen för att bekräfta det.', 'Naturligare hjälptext för lösenordsfältet som bekräftar att användaren skrev samma lösenord två gånger.'),
    444: ('Lösenordet har återställts.', 'Lösenordet har återställts', 'Tar bort slutpunkt eftersom källsträngen saknar meningsavslutande skiljetecken.'),
    446: ('Lösenordet har ändrats.', 'Lösenordet har ändrats', 'Tar bort slutpunkt eftersom källsträngen saknar meningsavslutande skiljetecken.'),
    451: ('Objektet för innehållstypen %(ct_id)s saknar en associerad modell.', 'Objektet för innehållstypen %(ct_id)s saknar en associerad modell', 'Tar bort slutpunkt eftersom källsträngen saknar meningsavslutande skiljetecken.'),
    452: ('Objektet %(obj_id)s för innehållstypen %(ct_id)s finns inte.', 'Objektet %(obj_id)s för innehållstypen %(ct_id)s finns inte', 'Tar bort slutpunkt eftersom källsträngen saknar meningsavslutande skiljetecken.'),
    453: ('Objekt av typen %(ct_name)s saknar metoden get_absolute_url().', 'Objekt av typen %(ct_name)s saknar metoden get_absolute_url()', 'Tar bort slutpunkt eftersom källsträngen saknar meningsavslutande skiljetecken.'),
    462: ('Det finns redan en statisk sida med URL:en %(url)s för webbplatsen %(site)s.', 'Det finns redan en statisk sida med URL:en %(url)s för webbplatsen %(site)s', 'Tar bort slutpunkt eftersom källsträngen saknar meningsavslutande skiljetecken.'),
    534: ('om %(count)s sekunder', 'om %(count)s\u00a0sekunder', 'Återställer det fasta mellanslag som Django uttryckligen kräver mellan antal och tidsenhet.'),
    535: ('om %(count)s minuter', 'om %(count)s\u00a0minuter', 'Återställer det fasta mellanslag som Django uttryckligen kräver mellan antal och tidsenhet.'),
    536: ('om %(count)s timmar', 'om %(count)s\u00a0timmar', 'Återställer det fasta mellanslag som Django uttryckligen kräver mellan antal och tidsenhet.'),
    566: ('Några okända nycklar skickades: %(keys)s', 'Några okända nycklar angavs: %(keys)s', '”Were provided” syftar på indata som angavs, inte på nycklar som skickades som meddelanden.'),
    648: ('Lettiska', 'Litauiska', 'Rättar fel språk: Lithuanian är litauiska; Lettiska motsvarar Latvian.'),
    720: ('Filändelsen “%(extension)s” är inte giltig. Giltiga filändelser är: %(allowed_extensions)s.', 'Filändelsen ”%(extension)s” är inte tillåten. Tillåtna filändelser är: %(allowed_extensions)s.', 'Rättar betydelsen av ”not allowed” och använder svenska citattecken.'),
    789: ('Fyll i ett giltigt tidsspann.', 'Ange en giltig tidslängd.', 'Samordnar termen med Django-fälttypen Duration, som redan översätts med ”tidslängd”.'),
    801: ('Ange giltig JSON.', 'Ange ett giltigt JSON-värde.', 'Gör felmeddelandet grammatiskt fullständigt och preciserar vad användaren ska ange.'),
    813: ('Värdet för InlineForeignKeyField matchar inte den överordnade instansen.', 'Värdet i det inbäddade formuläret stämmer inte med det överordnade objektet.', 'Tar bort ett internt Python-klassnamn som inte förekommer i källtexten och förklarar felet på svenska.'),
    914: ('CSRF-verifikation misslyckades. Förfrågan avbröts.', 'CSRF-kontrollen misslyckades. Begäran avbröts.', '”Begäran” är rätt term för HTTP request; ”förfrågan” betyder normalt en fråga eller inquiry.'),
    915: ('Du ser det här meddelandet eftersom HTTPS-webbplatsen kräver att webbläsaren skickar en Referer-header, men ingen skickades. Headern krävs av säkerhetsskäl så att webbläsaren inte kapas av tredje part.', 'Du ser det här meddelandet eftersom HTTPS-webbplatsen kräver att webbläsaren skickar ett Referer-huvud, men inget sådant skickades. Huvudet krävs av säkerhetsskäl för att förhindra att tredje part kapar webbläsaren.', 'Använder svensk HTTP-terminologi (huvud) i stället för det engelska header.'),
    916: ('Om du har konfigurerat webbläsaren så att den inte skickar Referer-headers aktiverar du dem igen, åtminstone för den här webbplatsen, HTTPS-anslutningar eller begäranden med samma ursprung (”same-origin”).', 'Om du har konfigurerat webbläsaren så att den inte skickar Referer-headers aktiverar du dem igen, åtminstone för den här webbplatsen, för HTTPS-anslutningar eller för begäranden med samma ursprung (”same-origin”).', 'Använder svensk pluralform ”huvuden” för HTTP-headers.'),
    917: ('Ta bort HTML-taggen <meta name="referrer" content="no-referrer"> eller HTTP-headern ”Referrer-Policy: no-referrer” om du använder någon av dem. CSRF-skyddet kräver headern ”Referer” för strikt kontroll av referer-värdet. Om du värnar om din integritet kan du använda alternativ som <a rel="noreferrer" …> för länkar till tredjepartswebbplatser.', 'Ta bort HTML-taggen <meta name="referrer" content="no-referrer"> eller HTTP-huvudet ”Referrer-Policy: no-referrer” om du använder någon av dem. CSRF-skyddet kräver Referer-huvudet för strikt kontroll av referer-värdet. Om du värnar om din integritet kan du använda alternativ som <a rel="noreferrer" …> för länkar till tredjepartswebbplatser.', 'Översätter den beskrivande termen HTTP header; bevarar de exakta protokollfältnamnen Referrer-Policy och Referer.'),
    928: ('Ogiltig datumsträng ”%(datestr)s” med formatet ”%(format)s”.', 'Ogiltig datumsträng ”%(datestr)s” med formatet ”%(format)s”', 'Tar bort slutpunkt eftersom källsträngen saknar meningsavslutande skiljetecken.'),
    929: ('Hittade inga %(verbose_name)s som matchar sökningen.', 'Hittade inga %(verbose_name)s som matchar sökningen', 'Tar bort slutpunkt eftersom källsträngen saknar meningsavslutande skiljetecken.'),
    932: ('Listan är tom och %(class_name)s.allow_empty är False.', 'Listan är tom och ”%(class_name)s.allow_empty” är False.', 'Markerar inställningsnamnet som kod/identifierare, i linje med källans citattecken.'),
    944: ('Ta kontakt, få hjälp eller bidra.', 'Ta kontakt, få hjälp eller bidra', 'Tar bort slutpunkt eftersom källsträngen saknar meningsavslutande skiljetecken.'),
}
changes=[]
for n,(before,after,reason) in fixes.items():
 r=rows[n-1];forms=r['target_forms'];key='other'
 current=forms.get(key,'')
 if n in (291,):
  if current != before: raise SystemExit(f'Unexpected current row {n}: {current!r}')
  continue
 if current != before: raise SystemExit(f'Unexpected current row {n}: {current!r}, expected {before!r}')
 if after != current:
  old=dict(forms);forms[key]=after
  changes.append({'order':n,'translation_id':r['translation_id'],'resource':r['resource'],'resource_name':r['resource_name'],'resource_string_id':r['resource_string_id'],'source_forms':r['source_forms'],'target_before':old,'target_after':dict(forms),'reason':reason})
# Preserve original live snapshot before mutating it.
(D/'reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'proposed-changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Django core Transifex review 2026-12-16','PO-Revision-Date':'2026-12-16 22:54+0100','Last-Translator':'Daniel Nylander <po@danielnylander.se>','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
targets=[]
for i,r in enumerate(rows,1):
 src=r['source_forms'];tgt=r['target_forms'];plural='one' in src and 'other' in src
 if plural:e=polib.POEntry(msgid=src['one'],msgid_plural=src['other'],msgstr_plural={0:tgt.get('one',''),1:tgt.get('other','')},msgctxt=f"{r['resource_name']}|{r['resource_string_id']}")
 else:e=polib.POEntry(msgid=src.get('other',''),msgstr=tgt.get('other',''),msgctxt=f"{r['resource_name']}|{r['resource_string_id']}")
 e.comment=f"Transifex ID: {r['translation_id']}\nReviewed order: {i}";po.append(e);targets.extend(tgt.values())
po.save(str(D/'reviewed.sv.po'));(D/'reviewed-targets.txt').write_text('\n'.join(targets)+'\n')
print('review rows',len(rows),'corrections',len(changes),'plural rows',sum('one' in r['source_forms'] for r in rows))
for c in changes:print(c['order'],repr(c['source_forms']),repr(c['target_before']),'=>',repr(c['target_after']))
