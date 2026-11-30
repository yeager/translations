import json,re,xml.etree.ElementTree as ET,polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
targets={
272760:'Det händer när avsändaren har stängts av.',
272762:'Lägg till minst en regel för gemenskapen innan du aktiverar DSA-rapportering.',
272764:'Inaktivera DSA-rapportering innan du tar bort alla regler för gemenskapen.',
272766:'API-nycklar med begränsade behörigheter kan inte användas för att begära HTML-sidor. Begär JSON-formatet i stället.',
272768:'En dold revision kan inte tas bort från listan. Visa den först och ta sedan bort den från listan.',
272770:'Använd gruppen alla för att ge anonyma användare åtkomst till en kategori.',
272772:'Det här kontot har accepterat en inbjudan och kan därför bara aktiveras med sin nuvarande e-postadress.',
272774:"Servern är konfigurerad för att skicka e-post via Amazon SES. Om du använder Amazon SNS för att skicka aviseringar om misslyckad e-postleverans till Discourse måste du lägga till SNS-ämnets ARN i <a href='%{base_path}/admin/site_settings/category/email?filter=aws_sns_topic_arn_allowlist'>aws_sns_topic_arn_allowlist</a>. Webhook-aviseringar från SNS-ämnen som inte finns i listan avvisas.",
272776:'Aktivera rapportering och modereringsverktyg enligt EU:s förordning om digitala tjänster (DSA). Kräver {{setting:dsa_community_rules}}.',
272778:'Grupp som tar emot anmälningar om olagligt innehåll och kontaktuppgifter till anmälaren. Standardvärde: administratörer.',
272780:'E-postadress som visas i modereringsmejl och systemmeddelanden när DSA-rapportering är aktiverad. Lämna fältet tomt om instruktioner för överklagande ska utelämnas från meddelandena.',
272782:'Definiera regler från användarvillkoren eller gemenskapens riktlinjer. Hänvisningen och förklaringen för varje regel ingår i DSA-motiveringar när en moderator väljer regeln.',
272784:'Tillåt bara användare som tillhör minst en av dessa Google-grupper att logga in med Google. Ange gruppens ID eller e-postadress. Kräver {{setting:google_oauth2_hd}}, {{setting:google_oauth2_hd_groups_service_account_admin_email}} och {{setting:google_oauth2_hd_groups_service_account_json}}. Om det inte går att hämta grupperna nekas inloggningen. Lämna fältet tomt om alla användare på den angivna domänen ska tillåtas.',
272786:"SNS-ämnen som får skicka Amazon SES-aviseringar om misslyckad e-postleverans till webbplatsens AWS-webhook. I Amazon SNS → Topics kopierar du den fullständiga Topic ARN som har angetts för aviseringar om misslyckad e-postleverans i Amazon SES, till exempel: arn:aws:sns:eu-west-1:123456789012:DiscourseBounces. Lägg till varje ARN separat. Lämna tomt om du inte använder SNS för aviseringar om misslyckad e-postleverans. <a href='https://docs.aws.amazon.com/ses/latest/dg/configure-sns-notifications.html'>Installationsanvisningar</a>.",
272788:'Namn på ditt företag eller din organisation.',
272790:'Formulera varje fråga i granskningskön så att ”Ja” alltid betyder att något är fel. Märk granskade objekt med ”Problem bekräftat” eller ”Inget problem hittades”, oavsett typ.',
272792:'Största antal ämnen som kontrolleras per omgång när statistiken för nästlade svar kompletteras i efterhand. Ange 0 om automatisk komplettering ska inaktiveras. Manuell förberedelse av statistiken behandlar ändå minst ett ämne per omgång.',
272794:'Visa ett flytande kategorikort när pekaren förs över en kategoritagg, om användaren har behörighet att visa kategorin.',
272796:'Standardvärdena för {{setting:hide_suspension_reasons}} och {{setting:hide_silencing_reasons}} ändras så att skälen för avstängning och tystning döljs för allmänheten. Om du tidigare har ändrat någon av inställningarna påverkas den inte av ändringen.',
272798:'Ersätter menyknappen högst upp på mobilskärmen med en flikrad längst ned. Navigeringsfältet i sidfoten har en flik för varje område på webbplatsen, en knapp för huvudmenyn och en knapp för att skriva nytt innehåll. Insticksmoduler kan lägga till egna menyval och undermenyer via ett nytt API.',
272800:'Du måste ange Google OAuth2-domänen och konfigurera inställningarna för gruppens tjänstekonto innan du lägger till tillåtna grupper.',
272802:'banderollbild',
272804:'grupplista',
272806:'medlemmar som visas från början',
272808:'sorteringsordning',
272810:'ta med beskrivning',
272812:'låt användare välja språk',
272814:'webbplats',
272816:'låt sökmotorer indexera översättningar',
272818:'visa översättningar för läsare'}
src=json.load(open(B/'batch-078-current-source-and-translations.json'));byid={x['id']:x for x in src}
if set(targets)!=set(byid):raise SystemExit('ID mismatch')
retained={272814:'webbplats'}
forms=[];po=polib.POFile();pot=polib.POFile();meta={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};po.metadata=meta;pot.metadata={'Project-Id-Version':'Discourse','Language':'en'}
protected={272774:['%{base_path}','aws_sns_topic_arn_allowlist','Amazon SES','Amazon SNS'],272776:['{{setting:dsa_community_rules}}','DSA'],272784:['{{setting:google_oauth2_hd}}','{{setting:google_oauth2_hd_groups_service_account_admin_email}}','{{setting:google_oauth2_hd_groups_service_account_json}}','Google'],272786:['arn:aws:sns:eu-west-1:123456789012:DiscourseBounces','Amazon SNS','Amazon SES','AWS','ARN','https://docs.aws.amazon.com/ses/latest/dg/configure-sns-notifications.html'],272796:['{{setting:hide_suspension_reasons}}','{{setting:hide_silencing_reasons}}'],272798:['API'],272800:['Google OAuth2']}
errors=[]
for sid,r in byid.items():
 text=targets[sid];existing=r.get('translations',[]);retain=False
 if sid in retained:
  if len(existing)!=1 or not existing[0].get('isPreTranslated') or existing[0].get('text')!=retained[sid]:errors.append({'id':sid,'error':'expected exact TM suggestion changed'})
  retain=True
 elif existing:errors.append({'id':sid,'error':'unexpected existing translation'})
 forms.append({'stringId':sid,'fileId':r['fileId'],'languageId':'sv','source':r['text'],'identifier':r['identifier'],'context':r.get('context',''),'text':text,**({'retainExisting':True} if retain else {})})
 po.append(polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr=text,comment=r.get('context','')));pot.append(polib.POEntry(msgctxt=str(sid),msgid=r['text'],msgstr='',comment=r.get('context','')))
 tags1=re.findall(r'<[^>]+>',r['text']);tags2=re.findall(r'<[^>]+>',text)
 if tags1!=tags2:errors.append({'id':sid,'error':'markup mismatch','source':tags1,'target':tags2})
 for url in re.findall(r'https?://[^\s\'"<>]+',r['text']):
  if url not in text:errors.append({'id':sid,'missingURL':url})
 for token in set(re.findall(r'%\{[^}]+\}',r['text']))|set(re.findall(r'\{\{setting:[^}]+\}\}',r['text'])):
  if r['text'].count(token)!=text.count(token):errors.append({'id':sid,'placeholderMismatch':token})
 for token in protected.get(sid,[]):
  if token not in text:errors.append({'id':sid,'missingLiteral':token})
 if r['text'].count('(')!=text.count('(') or r['text'].count(')')!=text.count(')'):errors.append({'id':sid,'error':'parenthesis mismatch'})
 lexical=re.sub(r'<[^>]+>|https?://[^\s\'"<>]+','',text)
 if re.search(r'(.)\1\1',lexical,re.I):errors.append({'id':sid,'error':'three identical letters'})
(B/'batch-078-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-078-reviewed.po'));pot.save(str(B/'batch-078-source.pot'));(B/'batch-078-sv-only.txt').write_text('\n'.join(x['text'] for x in forms)+'\n')
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 v={e.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):e.findtext('seg','') for e in tu.findall('./tuv')}
 if v.get('en') and v.get('sv'):mem.setdefault(v['en'],[]).append(v['sv'])
hits=[{'stringId':x['stringId'],'source':x['source'],'suggestions':mem[x['source']]} for x in forms if x['source'] in mem]
(B/'batch-078-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
(B/'batch-078-custom-checks.json').write_text(json.dumps({'checkedStrings':len(byid),'checkedForms':len(forms),'protectedLiterals':protected,'htmlTagsAndUrlsCompared':True,'placeholdersCompared':True,'parenthesesCompared':True,'errors':errors,'passed':not errors},ensure_ascii=False,indent=2)+'\n')
if errors:raise SystemExit(json.dumps(errors,ensure_ascii=False))
print(json.dumps({'strings':len(byid),'forms':len(forms),'retainedExactTM':sum(bool(x.get('retainExisting')) for x in forms),'tmHits':len(hits),'errors':errors},ensure_ascii=False))
