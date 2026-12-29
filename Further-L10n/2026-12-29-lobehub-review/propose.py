from pathlib import Path
import json,csv,shutil,difflib
p=Path(__file__).resolve().parent
fix={
'discover.search.result':'{{count}} resultat om <highlight>{{keyword}}</highlight>',
'discover.skills.categories.agent-to-agent-protocols.description':'Färdigheter för kommunikation, samordning och protokoll mellan agenter',
'discover.skills.categories.ai-llms.description':'AI-modellintegreringar, verktyg för språkmodeller och färdigheter inom promptutformning',
'discover.skills.categories.apple-apps-services.description':'Appar, tjänster och plattformsintegreringar i Apples ekosystem',
'discover.skills.categories.browser-automation.description':'Webbläsarstyrning, webbskrapning och automatisering av användargränssnitt',
'discover.skills.categories.calendar-scheduling.description':'Kalenderhantering, mötesbokning och tidsplanering',
'discover.skills.categories.clawdbot-tools.description':'Färdigheter och verktyg för Clawdbots ekosystem',
'discover.skills.categories.cli-utilities.description':'Kommandoradsverktyg, skalskript och terminalverktyg',
'discover.skills.categories.devops-cloud.description':'DevOps-flöden, molninfrastruktur och driftsättning',
'discover.skills.categories.health-fitness.description':'Hälsoövervakning, träningsplanering och välbefinnande',
'discover.skills.categories.media-streaming.description':'Medieuppspelning, strömningsplattformar och innehållsleverans',
'discover.skills.categories.personal-development.description':'Personlig utveckling, vanebildning och självförbättring',
'setting.settingSystemTools.appEnvironment.electron.desc':'Version av Electron-ramverket',
'setting.settingsSearch.tabKeywords.webhooks':'webhooks, webhook-URL, återanrop, HTTP-utlösare',
'project.overview.context.location.emptySandboxDesc':'Startar i en tom mapp utan projektmiljön',
'setting.accountDeletion.processingMessage':'Ditt konto raderas …',
'models.MiniMax-Hailuo-02.description':'Nästa generations modell för videogenerering, MiniMax Hailuo 02, har släppts officiellt med stöd för 1080p och videor på 10 sekunder.',
'models.MiniMax-M3.description':'MiniMax-M3 är en avancerad multimodal modell med inbyggd bild- och videoförståelse, resonemang över långa kontexter och god förmåga inom kodning och agentarbete.',
'models.MiniMax-M4.description':'MiniMax M4 är MiniMax flaggskeppsmodell för långvarigt kod- och agentarbete, med inbyggd bild- och videoförståelse och justerbart resonemangsdjup.',
'models.minimax/minimax-m4.description':'MiniMax M4 är MiniMax flaggskeppsmodell för långvarigt kod- och agentarbete, med inbyggd bild- och videoförståelse och justerbart resonemangsdjup.',
'models.MiniMaxAI/MiniMax-M2.5.description':'MiniMax-M2.5 är den senaste stora språkmodellen från MiniMax. Den har tränats med storskalig förstärkningsinlärning i hundratusentals komplexa verkliga miljöer. Med en MoE-arkitektur på 229 miljarder parametrar presterar den på branschledande nivå inom programmering, agenters verktygsanrop, sökning och kontorsarbete.',
'models.Pro/MiniMaxAI/MiniMax-M2.5.description':'MiniMax-M2.5 är den senaste stora språkmodellen från MiniMax. Den har tränats med storskalig förstärkningsinlärning i hundratusentals komplexa verkliga miljöer. Med en MoE-arkitektur på 229 miljarder parametrar presterar den på branschledande nivå inom programmering, agenters verktygsanrop, sökning och kontorsarbete.',
'models.OmniConsistency.description':'OmniConsistency förbättrar stilkonsekvens och generalisering vid bild-till-bild-uppgifter genom storskaliga diffusionsbaserade transformermodeller (DiT) och parade stiliserade data, vilket motverkar försämrad stil.',
'models.PaddlePaddle/PaddleOCR-VL-1.5.description':'PaddleOCR-VL-1.5 är en uppgraderad version av serien PaddleOCR-VL. Den når 94,5 % träffsäkerhet i dokumenttolkningstestet OmniDocBench v1.5 och överträffar ledande allmänna stora modeller och specialiserade dokumenttolkningsmodeller. Den stöder lokalisering av dokumentelement med oregelbundna begränsningsrutor och hanterar skannade, snedställda och skärmdumpade bilder.',
'models.wan2.2-kf2v-flash.description':'Wanxiang 2.2, snabbversion',
'models.wan2.2-kf2v-plus.description':'Wanxiang 2.2, plusversion',
}
fix.update({'models.ERNIE-3.5-128K.description': 'Baidus flaggskeppsmodell är en stor språkmodell som tränats på omfattande kinesiska och engelska textkorpusar. Den har bred förmåga inom chatt, innehållsskapande och användning av insticksmoduler. Den stöder automatisk integrering av Baidu Search för aktuella svar.', 'models.ERNIE-3.5-8K-Preview.description': 'Baidus flaggskeppsmodell är en stor språkmodell som tränats på omfattande kinesiska och engelska textkorpusar. Den har bred förmåga inom chatt, innehållsskapande och användning av insticksmoduler. Den stöder automatisk integrering av Baidu Search för aktuella svar.', 'models.ERNIE-3.5-8K.description': 'Baidus flaggskeppsmodell är en stor språkmodell som tränats på omfattande kinesiska och engelska textkorpusar. Den har bred förmåga inom chatt, innehållsskapande och användning av insticksmoduler. Den stöder automatisk integrering av Baidu Search för aktuella svar.', 'models.ERNIE-4.0-8K-Latest.description': 'Baidus mycket stora flaggskeppsmodell har förbättrats på flera områden jämfört med ERNIE 3.5 och passar för komplexa uppgifter inom olika domäner. Den stöder integrering av Baidu Search för aktuella svar.', 'models.ERNIE-4.0-8K-Preview.description': 'Baidus mycket stora flaggskeppsmodell har förbättrats på flera områden jämfört med ERNIE 3.5 och passar för komplexa uppgifter inom olika domäner. Den stöder integrering av Baidu Search för aktuella svar.', 'models.ERNIE-4.0-Turbo-8K-Latest.description': 'Baidus mycket stora flaggskeppsmodell har god övergripande prestanda för komplexa uppgifter. Den stöder integrering av Baidu Search för aktuella svar och överträffar ERNIE 4.0.', 'models.ERNIE-4.0-Turbo-8K-Preview.description': 'Baidus mycket stora flaggskeppsmodell har god övergripande prestanda för komplexa uppgifter. Den stöder integrering av Baidu Search för aktuella svar och överträffar ERNIE 4.0.', 'models.ERNIE-Character-8K.description': 'Baidus språkmodell för spelkaraktärer, kundservice och rollspel ger bättre konsekvens i personligheten, följer instruktioner bättre och har förbättrad resonemangsförmåga.', 'models.ERNIE-Lite-Pro-128K.description': 'Baidus lätta språkmodell balanserar kvalitet och inferensprestanda. Den är bättre än ERNIE Lite och passar för acceleratorer med begränsad beräkningskapacitet.', 'models.ERNIE-Speed-128K.description': 'Baidus senaste högpresterande språkmodell (2024) har bred förmåga och utmärkt resonemangsförmåga. Den passar som grund för finjustering till specifika användningsområden.', 'models.ERNIE-Speed-Pro-128K.description': 'Baidus senaste högpresterande språkmodell (2024) har bred förmåga och utmärkt resonemangsförmåga. Den är bättre än ERNIE Speed och passar som grund för finjustering.', 'models.generalv3.5.description': 'Spark Max är den mest funktionsrika versionen och stöder webbsökning och många inbyggda insticksmoduler. Optimerade kärnfunktioner, systemroller och funktionsanrop ger hög prestanda även vid komplex användning.', 'models.generalv3.description': 'Spark Pro är en högpresterande språkmodell optimerad för yrkesområden med fokus på matematik, programmering, vård och utbildning. Den har webbsökning och inbyggda insticksmoduler för exempelvis väder och datum. Den ger hög prestanda och effektivitet vid komplexa kunskapsfrågor, språkförståelse och avancerat textskapande och passar därför professionell användning.', 'agent.share.settings.tools.ownerCredentials': 'Besökare använder MCP-servrar, anslutningar och insticksmoduler med dina konton och inloggningsuppgifter.', 'auth.loginGuide.f4': 'Utforska kraftfulla insticksmoduler', 'setting.tools.legacyConnector.upgradeDesc': 'Den här anslutningen använder fortfarande det äldre formatet för insticksmoduler. Konfigurera den för att slutföra uppgraderingen och hantera sedan dess verktygsbehörigheter här.', 'setting.market.skills.github.desc': 'Klistra in en länk till ett kodförråd eller en mapp. Alla SKILL.md-filer hittas, både i roten, i skills/, i .claude/skills/, i mappar för insticksmoduler och längre ned.', 'common.cmdk.keywords.marketplace': 'insticksmodul insticksmoduler marknadsplats marknad gemenskap utforska agent färdighet anslutning modell leverantör mcp'})
def walk(d,k=''):
 for n,v in d.items():
  key=k+'.'+n if k else n
  if isinstance(v,dict):yield from walk(v,key)
  elif isinstance(v,str):yield key,d,n,v
found=set();changes=[]
for f in sorted((p/'sv-SE').glob('*.json')):
 d=json.loads(f.read_text()); changed=False
 for k,node,n,old in walk(d):
  ident=f.stem+'.'+k
  if ident in fix:
   found.add(ident);node[n]=fix[ident];changed=True
   changes.append([ident,old,fix[ident]])
 if changed:
  out=p/'proposed/locales/sv-SE'/f.name;out.parent.mkdir(parents=True,exist_ok=True)
  out.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
assert found==set(fix),set(fix)-found
with (p/'proposed-changes.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['key','previous','revised']);w.writerows(changes)
patch=[]
for f in sorted((p/'proposed/locales/sv-SE').glob('*.json')):
 rel='locales/sv-SE/'+f.name
 patch.append(''.join(difflib.unified_diff((p/'sv-SE'/f.name).read_text().splitlines(True),f.read_text().splitlines(True),fromfile='a/'+rel,tofile='b/'+rel)))
(p/'proposed.patch').write_text(''.join(patch))
print(len(changes),'proposed corrections')
