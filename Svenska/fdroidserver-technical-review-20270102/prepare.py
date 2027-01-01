from pathlib import Path
import sys,polib,json
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
r=session.get(BASE+'/api/translations/f-droid/fdroidserver/sv/file/',params={'format':'po'},timeout=120)
r.raise_for_status()
po=polib.pofile(r.text)
fixes={
'Base URL to mirror, can include the index signing key using the query string: ?fingerprint=':'Bas-URL för en spegel. Kan innehålla indexets signeringsnyckel via frågesträngen ?fingerprint=',
'Run over {cibase} to find -debug.apk. and skip repo_basedir {repo_basedir}':'Sök igenom {cibase} efter -debug.apk och hoppa över repo_basedir {repo_basedir}',
'apksigner in build-tools;{version} passes APKs with invalid v3 signatures, ignoring.':'apksigner i build-tools;{version} godkänner APK-filer med ogiltiga v3-signaturer. Ignorerar resultatet.',
'Would you like to download and install F-Droid.apk via adb? (YES/no)':'Vill du hämta och installera F-Droid.apk via adb? (YES/no)',
'Using Java\'s jarsigner, not recommended for verifying APKs! Use apksigner':'Använder Javas jarsigner, som inte rekommenderas för verifiering av APK-filer. Använd apksigner.',
'Refusing to sign \'{path}\', file exists in both {dir1} and {dir2} folder.':'Vägrar signera ”{path}” eftersom filen finns i både {dir1} och {dir2}.',
'CurrentVersionCode {cv} is less than oldest build entry {versionCode}':'CurrentVersionCode {cv} är lägre än versionCode {versionCode} för den äldsta byggposten',
'App has NoSourceSince or ArchivePolicy "0 versions" or 0 but AutoUpdateMode or UpdateCheckMode are not None':'Appen har NoSourceSince eller ArchivePolicy ”0 versions” eller 0, men AutoUpdateMode eller UpdateCheckMode är inte None',
'Error deploying \'github_releases\', {} not present. (You might need to run `fdroid update` first.)':'Fel vid distribution av ”github_releases”. {} saknas. (Du kan behöva köra `fdroid update` först.)',
'latest build recipe is newer: old vercode={old}, new vercode={new}':'Det senaste byggreceptet är nyare: tidigare vercode={old}, nytt vercode={new}',
'This command requires a signing key, you can create one using: fdroid update --create-key':'Kommandot kräver en signeringsnyckel. Du kan skapa en med fdroid update --create-key',
'To complete the setup, add your APKs to "%s"\nthen run "fdroid update -c; fdroid update".  You might also want to edit\n"config.yml" to set the URL, repo name, and more.  You should also set up\na signing key (a temporary one might have been automatically generated).\n\nFor more info: https://f-droid.org/docs/Setup_an_F-Droid_App_Repo\nand https://f-droid.org/docs/Signing_Process':'För att slutföra konfigurationen lägger du till dina APK-filer i ”%s”\noch kör sedan ”fdroid update -c; fdroid update”. Du kan också redigera\n”config.yml” för att ange URL, förrådsnamn med mera. Konfigurera även\nen signeringsnyckel (en tillfällig kan ha genererats automatiskt).\n\nMer information finns på https://f-droid.org/docs/Setup_an_F-Droid_App_Repo\noch https://f-droid.org/docs/Signing_Process',
}
focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[]
for e in po:
 if e.msgid not in fixes or e.obsolete or e.fuzzy:continue
 v=fixes[e.msgid]
 if v==e.msgstr:continue
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=v))
 e.msgstr=v
 focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=v))
assert len(changes)==len(fixes),(len(changes),len(fixes))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'sv-full.po'));focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Prepared',len(changes))
