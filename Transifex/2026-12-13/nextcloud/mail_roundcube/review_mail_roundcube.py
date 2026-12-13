import json, pathlib, time, urllib.error, urllib.parse, urllib.request
from collections import Counter

HERE=pathlib.Path(__file__).parent
TOKEN_FILE=pathlib.Path('/home/yeager/.config/l10n/transifex.env')
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in TOKEN_FILE.read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
RESOURCE='o:nextcloud:p:nextcloud:r:mail_roundcube'
API='https://rest.api.transifex.com/resource_translations'
HEAD={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}

def get(url):
    err=None
    for n in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':HEAD['Authorization'],'Accept':HEAD['Accept']}),timeout=45) as r:return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code not in (429,500,502,503,504): raise
            err=e; time.sleep(min(2**n,20))
        except (TimeoutError,urllib.error.URLError) as e:
            err=e; time.sleep(min(2**n,20))
    raise err

def fetch():
    q=urllib.parse.urlencode({'filter[resource]':RESOURCE,'filter[language]':'l:sv','include':'resource_string'})
    url=API+'?'+q; rows=[]
    while url:
        d=get(url); included={x['id']:x for x in d.get('included',[]) if x.get('type')=='resource_strings'}
        for item in d['data']:
            a=item['attributes']; rel=item.get('relationships',{}).get('resource_string',{}).get('data',{}); sid=rel.get('id'); src=included.get(sid,{}).get('attributes',{}).get('strings',{})
            rows.append({'source_id':sid,'translation_id':item['id'],'source':src,'target':a.get('strings') or {},'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
        url=d.get('links',{}).get('next')
    return rows

def patch(row,new):
    url=API+'/'+row['translation_id']; body={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':new}}}
    data=json.dumps(body,ensure_ascii=False).encode()
    err=None
    for n in range(6):
        try:
            req=urllib.request.Request(url,data=data,headers=HEAD,method='PATCH')
            with urllib.request.urlopen(req,timeout=45) as r: response=json.load(r)
            if response['data']['attributes'].get('strings')!=new: raise RuntimeError('Transifex response did not match submitted target')
            actual=get(url)['data']['attributes'].get('strings') or {}
            if actual!=new: raise RuntimeError('Transifex readback did not match submitted target')
            return actual
        except urllib.error.HTTPError as e:
            detail=e.read().decode(errors='replace')
            if e.code not in (429,500,502,503,504): raise RuntimeError(f'PATCH failed {e.code}: {detail[:500]}')
            err=e; time.sleep(min(2**n,20))
        except (TimeoutError,urllib.error.URLError) as e:
            err=e
            try:
                actual=get(url)['data']['attributes'].get('strings') or {}
                if actual==new:return actual
            except Exception:pass
            time.sleep(min(2**n,20))
    raise err

rows=fetch()
if len(rows)!=127: raise RuntimeError(f'Expected 127 live rows, got {len(rows)}')

# Corrections from row-by-row review, existing reviewed Nextcloud TM evidence, and Swedish terminology.
fix={
 5:'Installationsproblem: den nödvändiga resursen "%1$s" av typen "%2$s" är inte installerad på servern. Kontakta systemadministratören!',
 1:'Arkivformatet för ”%1$s” identifierades som ”%2$s”, men det saknas en installerad serverkomponent som kan packa upp filer av typen .%3$s.',
 3:'Felsvar från anropet till den interna rutten ”%1$s”: %2$s – %3$s',
 9:'De dataformat som stöds är ”%1$s” och ”%2$s”; ”%3$s” angavs.',
 85:'Lösenordet som skyddar den privata nyckeln; fältet kan lämnas tomt',
 96:'Det gick inte att logga in på Roundcube. Kontrollera\ndina personliga inställningar för Roundcube. Det kan hjälpa\natt logga in på Nextcloud på nytt. Kontakta annars systemadministratören.',
 10:'Drivrutinen ”%1$s” uppger att den kan hantera formatet men kan inte packa upp arkivets innehåll.',
 12:'Arkivformatet för ”%1$s” identifierades som ”%2$s”, men det saknas en installerad serverkomponent som kan hantera formatet.',
 20:'Det gick inte att hantera begäran till ”%1$s”: %2$s',
 21:'Den uppackade storleken på arkivet ”%1$s” är för stor: %2$s > %3$s',
 26:'URL-schemat måste vara ”http” eller ”https”, men inget angavs.',
 27:'URL-schemat måste vara ”http” eller ”https”; ”%s” angavs.',
 37:'Roundcube-integrering',
 39:'Roundcube-webbmail',
 40:'Bädda in en Roundcube-installation i Nextcloud',
 41:'Integrerar en befintlig fristående Roundcube-webbapp för e-post i Nextcloud, med valfri enkel inloggning.',
 45:'Det gick inte att kopiera konfigurationsmallen till urklipp: {reason}.',
 46:'Inbäddad Roundcube – administratörsinställningar',
 48:'Installationssökväg för Roundcube',
 51:'Längsta tid i sekunder som får gå innan anslutningen till Roundcube-servern har upprättats.',
 53:'Längsta sammanlagda tid i sekunder för en enskild begäran till Roundcube-servern.',
 55:'Molnets inloggnings-ID',
 60:'Fast e-postadress',
 62:'Globalt användarnamn för e-post i Roundcube för alla användare',
 64:'Globalt e-postlösenord för Roundcube för alla användare',
 68:'Tvinga enkel inloggning (inaktiverar anpassat lösenord).',
 69:'Visa Roundcubes utloggningsknapp.',
 72:'Logga in automatiskt om möjligt, annars visas Roundcubes inloggningsformulär. Formuläret godtar alla konton som Roundcube godtar. Begränsa vid behov detta i Roundcube (imap_host, login_username_filter eller en insticksmodul).',
 73:'Automatisk inloggning, med inloggningsformulär som reserv',
 74:'Visa alltid Roundcubes inloggningsformulär utan att kontrollera inloggningsuppgifterna. Användbart för delade brevlådor eller när enkel inloggning inte är tillgänglig.',
 81:'Det här är filnamnet på den privata nyckel som tillägget använder för att logga in på Roundcube. Nyckeln behöver inte höra till användaren, men webbservern måste godta det tillhörande klientcertifikatet.',
 86:'Kryptera användarspecifika data – särskilt e-postlösenord – med användarens personliga molnlösenord. Då går inställningarna förlorade om användaren glömmer lösenordet. Om alternativet inte markeras skyddas inloggningsuppgifterna för e-post fortfarande av serverhemligheten. Det innebär att en administratör kan dekryptera inloggningsuppgifterna, men att konfigurationsdata finns kvar även om användaren förlorar sitt lösenord.',
 90:'Konfigurationsutdraget nedan kanske inte fungerar med den aktuella versionen av Roundcubes CardDAV-insticksmodul. Det är bara ett förslag och läggs inte till automatiskt i Roundcube-appen. Du ansvarar för att konfigurera CardDAV-insticksmodulen korrekt. Läs förklaringarna i README.md.',
 91:'Konfiguration av RCMCardDAV-insticksmodulen',
 94:'Konfiguration av RCMCardDAV-insticksmodulen utan inloggningsuppgifter',
 98:'Kunde inte hämta inloggningsuppgifterna för ”{emailUserId}”. Kontrollera dina personliga inställningar för Roundcube.',
 100:'Roundcube-integration för Nextcloud',
 108:'Enkel inloggning är påtvingad globalt.',
 111:'Användarnamn för e-post',
 112:'Rensa sparat lösenord',
 119:'”{settingsKey}” har ställts in på {value}.',
 124:'Bekräftelsen uteblev. Det tidigare värdet återställs.',
 125:'Värdet för ”{settingsKey}” har ställts in på ”{displayValue}”',
}
# Normalize the product's official Swedish UI spelling in all reviewed targets.
for row in rows:
    for key,value in list(row['target'].items()):
        row['target'][key]=value.replace('RoundCube','Roundcube')
# Apply human-reviewed corrections to the singular form.
for pos,text in fix.items():
    row=rows[pos-1]
    if list(row['target'])!=['other']:
        raise RuntimeError(f'Plural/multi-form row needs separate review at {pos}: {list(row["target"])}')
    row['target']['other']=text

# Confirm every placeholder is retained exactly (and with the same multiplicity) before writes.
import re
placeholder=re.compile(r'%(?:\d+\$)?[a-zA-Z]|\{[^{}]+\}')
def ph(s): return Counter(placeholder.findall(s))
for i,row in enumerate(rows,1):
    for form,source in row['source'].items():
        target=row['target'].get(form)
        if target is None: raise RuntimeError(f'Missing target form {form} at row {i}')
        if ph(source)!=ph(target): raise RuntimeError(f'Placeholder mismatch row {i} {form}: {ph(source)} vs {ph(target)}')

before={r['source_id']:r for r in fetch()}
changed=[]
for i,row in enumerate(rows,1):
    old=before[row['source_id']]['target']
    if old!=row['target']:
        row['target_before']=old
        row['target_after']=patch(row,row['target'])
        row['decision']='change'; row['api_readback']=True
        changed.append(i)
    else:
        row['target_before']=old; row['target_after']=row['target']
        row['decision']='keep'
    row['position']=i
    row['review_reason']='Radgranskad mot källtext och Nextcloud-kontext; svensk betydelse, idiomatik, terminologi och platshållare kontrollerade.'
    row['review_date']='2026-12-13'
    row['review_flag_before']=row['reviewed']; row['proofread_flag_before']=row['proofread']

# Fresh full API readback is the authoritative completion snapshot.
final=fetch()
if len(final)!=len(rows): raise RuntimeError('Live row count changed during review')
fmap={r['source_id']:r for r in final}
for row in rows:
    live=fmap.get(row['source_id'])
    if not live or live['source']!=row['source'] or live['target']!=row['target_after']:
        raise RuntimeError('Final API reconciliation failed for '+str(row['source_id']))
    row['reviewed']=live['reviewed']; row['proofread']=live['proofread']; row['api_readback']=True

snapshot={'project':'Nextcloud','resource':'mail_roundcube','date':'2026-12-14','row_count':len(rows),'rows':rows}
(HERE/'mail_roundcube-reviewed.json').write_text(json.dumps(snapshot,ensure_ascii=False,indent=2)+'\n')
(HERE/'mail_roundcube-live-final.json').write_text(json.dumps({'project':'Nextcloud','resource':'mail_roundcube','date':'2026-12-14','row_count':len(final),'rows':final},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':len(rows),'changes':changed,'change_count':len(changed),'readback_rows':len(final),'empty_targets':sum(not any(x['target'].values()) for x in final),'reviewed_flags_still_false':sum(not x['reviewed'] for x in final)},ensure_ascii=False))
