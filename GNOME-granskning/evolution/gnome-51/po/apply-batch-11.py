import json, polib
from pathlib import Path
p=Path('GNOME-granskning/evolution/gnome-51/po')
po_path=p/'evolution.gnome-51.sv.reviewed.po';po=polib.pofile(str(po_path))
fix={
806:'Års_vy',
808:'Som i mappen _Skickat',
814:'Som i mappen Skickat i bre_d vy',
819:'Det gick inte att öppna adressboken.',
820:'Det gick inte att kommunicera med LDAP-servern.',
821:'Den här adressboksservern har inga föreslagna sökbaser.',
822:'Den här servern stöder inte schemainformation för LDAPv3.',
823:'Det gick inte att hämta schemainformationen för LDAP-servern.',
824:'LDAP-servern svarade inte med giltig schemainformation.',
825:'Det gick inte att ta bort adressboken.',
827:'Den här adressboken tas bort permanent.',
828:'_Behåll',
830:'Adressboken ”{0}” tas bort permanent från servern. Vill du fortsätta?',
833:'Det går inte att öppna adressboken ”{0}”',
834:'Sökningen kunde inte genomföras.',
835:'Det gick inte att uppdatera adressboken ”{0}”',
837:'Du har ändrat kontakten. Vill du spara ändringarna?',
839:'Det går inte att flytta kontakten.',
840:'Du försöker flytta en kontakt från en adressbok till en annan, men den kan inte tas bort från källadressboken. Vill du spara en kopia i stället?',
841:'Bilden du har valt är stor. Vill du ändra storlek på den och spara den?',
842:'Storleken får vara högst 1024 x 1024 bildpunkter.',
844:'_Använd som den är',
846:'Det går inte att spara {0}.',
847:'Fel när {0} sparas till {1}: {2}',
849:'Det finns redan en kontakt med den här adressen. Vill du ändå lägga till ett nytt kontaktkort med samma adress?',
852:'Du försöker lägga till adresser som redan finns i den här listan. Vill du ändå lägga till dem?',
854:'Lägg till även dubbletter',
857:'Det gick inte att ta bort kontakten',
859:'Det går inte att lägga till en ny kontakt',
860:'Adressboken ”{0}” är skrivskyddad och kan inte ändras. Välj en annan adressbok i sidopanelen i vyn Kontakter.',
861:'Det går inte att spara kontakten eftersom adressboken fortfarande öppnas',
862:'Det går inte att spara en kontakt i adressboken ”{0}” eftersom den fortfarande öppnas. Vänta tills den har öppnats eller välj en annan adressbok.',
863:'Något gick fel när kontakten visades',
864:'En WebKitWebProcess kraschade när kontakten visades. Försök igen genom att gå till en annan kontakt och sedan tillbaka. Rapportera felet i GNOME GitLab om problemet kvarstår.',
865:'Det gick inte att uppdatera listan över adressböcker för kontot',
866:'Vill du ta bort kontaktbilden?',
867:'_Behåll bilden',
868:'_Ta bort',
870:'Kontakten ”{0}” finns redan i adressboken ”{1}”. Vill du lägga till en kopia i stället?',
873:'Visa telefonnummer',
875:'Visa snabbmeddelandeadresser',
877:'Visa avsnittet Arbete',
879:'Visa övriga uppgifter',
}
for i,t in fix.items():po[i].msgstr=t
po.save(str(po_path))
mp=p/'row-review-progress.json';m=json.loads(mp.read_text());rs=m['reviewed_keys'];seen={x['po_index'] for x in rs}
new_rows=0
for i in range(800,880):
 if i in seen: continue
 rs.append({'msgid':po[i].msgid,'msgctxt':po[i].msgctxt or None,'po_index':i,'result':'corrected' if (po[i].msgstr!=old[i].msgstr or po[i].msgstr_plural!=old[i].msgstr_plural) else 'reviewed-no-change','reviewed_date':'2026-12-05','batch':'batch-11'}); new_rows+=1
rs.sort(key=lambda x:x['po_index']);m['reviewed_keys']=rs;m['reviewed_count']=len(rs);m['remaining_count']=6388-len(rs);m.setdefault('batches',[]).append({'batch':'batch-11','range':'POT entries 800–879','rows_reviewed':new_rows,'corrected':sum(po[i].msgstr!=old[i].msgstr or po[i].msgstr_plural!=old[i].msgstr_plural for i in range(800,880)),'new_translations':0});mp.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('batch rows',new_rows,'corrections',sum(po[i].msgstr!=old[i].msgstr or po[i].msgstr_plural!=old[i].msgstr_plural for i in range(800,880)),'reviewed total',len(rs),'remaining',m['remaining_count'])
