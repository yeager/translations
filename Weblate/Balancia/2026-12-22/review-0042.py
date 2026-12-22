import json
from pathlib import Path
r=Path(__file__).parent
rows=json.loads((r/'batch-0042-candidates.json').read_text())['results']
t={
'cloudBackup.rotate.title':'Skapa en ny återställningsnyckel?',
'cloudBackup.rotate.body':'Nya säkerhetskopior krypteras med den nya nyckeln. Äldre säkerhetskopior kan bara öppnas med nyckeln som användes när de skapades. Spara därför den gamla nyckeln så länge du vill kunna läsa dem.',
'cloudBackup.rotate.confirm':'Skapa en ny nyckel',
'cloudBackup.rotate.cancel':'Behåll min nuvarande nyckel',
'cloudBackup.rotate.newTitle':'Skapa en ny återställningsnyckel',
'cloudBackup.rotate.cardTitle':'Din nya återställningsnyckel',
'cloudBackup.rotate.newIntro':'Från och med nu krypteras säkerhetskopior med den här nyckeln. Äldre säkerhetskopior kräver fortfarande den gamla.',
'cloudBackup.admin.title':'Molntjänster för säkerhetskopiering',
'cloudBackup.admin.help':'Här väljer du vilka tjänster användarna på den här servern kan säkerhetskopiera till.',
'cloudBackup.admin.accounts':'Logga in med ett konto',
'cloudBackup.admin.own':'Egen server eller lagring',
'cloudBackup.admin.experimental':'Experimentellt',
'cloudBackup.admin.ready':'Tillgänglig',
'cloudBackup.admin.off':'Av',
'cloudBackup.admin.sharedApp':'Tillgänglig · alla ansluter med en knapp',
'cloudBackup.admin.ownApp':'Tillgänglig · alla använder sin egen app',
'cloudBackup.admin.appHint':'För att erbjuda anslutning med en knapp anger du {id} och {secret}.',
'cloudBackup.admin.envHint':'Aktivera med miljövariabeln {name}.',
'cloudBackup.admin.lanTitle':'Lokalt nätverk',
'cloudBackup.admin.lanLabel':'Tillåt säkerhetskopiering till servrar i det lokala nätverket',
'cloudBackup.admin.lanHelp':'Gör det möjligt för användare att säkerhetskopiera till en NAS eller Nextcloud i sitt eget nätverk.',
'cloudBackup.admin.lanWarn':'När det här är aktiverat kan alla användare få servern att ansluta till interna adresser.',
'cloudBackup.admin.lanOff':'Av',
'cloudBackup.admin.lanOn':'På',
'cloudBackup.admin.lanEnv':'Styrs av miljövariabeln {name}.',
'userSettings.passwordWasSet':'Lösenordet har angetts.',
'userSettings.passwordSaveFirst':'Ange lösenord',
'serverErrors.passwordAlreadySet':'Kontot har redan ett lösenord.',
}
assert len(t)==28,(len(t),set(t)-{x['context'] for x in rows},{x['context'] for x in rows}-set(t))
assert set(t)=={x['context'] for x in rows}
(r/'reviewed-delta-0042.json').write_text(json.dumps({x['context']:t[x['context']] for x in rows},ensure_ascii=False,indent=2)+'\n')
w=json.loads((r/'sv-working-after-0041.json').read_text())
for ctx,val in t.items():
 parts=ctx.split('.');o=w
 for k in parts[:-1]:o=o[k]
 o[parts[-1]]=val
(r/'sv-working-after-0042.json').write_text(json.dumps(w,ensure_ascii=False,indent=2)+'\n')
(r/'reviewed-text-0042.txt').write_text('\n'.join(f'{x["context"]}\t{x["source"][0]}\t{t[x["context"]]}' for x in rows)+'\n')
print('reviewed',len(t))
