#!/usr/bin/env python3
"""Fourth bounded set of exact-source advisory corrections; never submit."""
import json
from pathlib import Path
from ddtp_correct_fallback_lists_001 import para,listing
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent

CORRECTIONS={
'terminology':('Terminalemulator baserad på Enlightenments EFL',[
 ('Den emulerar en något utökad vt100-terminal med fler funktioner och visuella effekter:',[
  'De flesta styrsekvenser som stöds av xterm, rxvt och Xterm med 256 färger fungerar','Stöd för bakgrundseffekter, genomskinlighet samt bitmapps- och skalbara teckensnitt','Teman för utseende och layout samt visuell signal','Identifiering av URL:er, filsökvägar och e-postadresser samt hantering av länkar','Visning av länkinnehåll direkt i terminalen','Stöd för flera markeringar och buffertar vid kopiering och inklistring','Fungerar i X11, Wayland och direkt i Linux bildrutebuffert (fbcon)','Styrning med finger eller pekskärm och skalning enligt gränssnittets skalfaktor','Rendering med OpenGL, OpenGL-ES2 eller programvara','Kan visa multimedia direkt i terminalen, använda flera flikar och delas i flera paneler','Blockmarkering av text samt dra och släpp av textmarkeringar och länkar','Kan strömma media från URL:er','Flikväxlaren visar levande miniatyrbilder av innehållet','En process kan hantera flera fönster och terminaler'])]),
'dpf-plugins-common':('Samling av ljudinsticksmoduler från DISTRHO (gemensamma filer)',[
 'Gemensamma filer för en samling DPF-baserade insticksmoduler i formaten CLAP, LADSPA, DSSI, LV2, VST2 och VST3.',
 ('Följande insticksmoduler och paket ingår:',[
  'glBars','Kars','Mini-Series (3BandEQ, 3BandSplitter, PingPongPan)','ndc-Plugs (Amplitude Imposer, Cycle Shifter, Soul Force)','MVerb','Nekobi','ProM'],'-')]),
'python3-psycopg':('PostgreSQL-databasadapter för Python 3',[
 'Psycopg 3 är en nyutvecklad PostgreSQL-databasadapter för programmeringsspråket Python.',
 'Psycopg 3 är en fullständig omskrivning av Psycopg 2. Den behåller den grundläggande arkitekturen som omsluter libpq och utformningen av DB-API-gränssnittet men har nya funktioner för att fungera bättre med nyare versioner av Python och PostgreSQL.',
 'På Python-sidan möjliggör Psycopg 3 samtidighet baserad på asyncio och statisk typning. Många förbättringar av Python-gränssnittet gör biblioteket enklare och mer idiomatiskt att använda.',
 'På PostgreSQL-sidan använder Psycopg 3 parametrar och förberedda satser på serversidan, binära parametrar och ett omfattande stöd för COPY-operationer.',
 ('Psycopg 3 har ett välbekant gränssnitt för den som har använt Psycopg 2 eller någon annan databasadapter enligt `DB-API 2.0`. Samtidigt kan man använda moderna funktioner i PostgreSQL och Python, såsom:',[
  'Strikt och stark typning','Asynkront stöd','Bindning av parametrar på serversidan','Binär kommunikation','Väl integrerat stöd för COPY','Direkt åtkomst till libpq-funktioner'],'-')]),
'megacmd':('MEGA-molnlagring – kommandoradsklient',[
 'MEGAcmd är ett paket med ett kommandoradsgränssnitt (CLI) utvecklat av MEGA Limited. Det ger tillgång till MEGA:s molnlagring direkt från terminalen. Det har omfattande funktioner för att komma åt, synkronisera, ladda upp och ladda ned filer från ett MEGA-konto samt hantera mappar lokalt och på fjärrsidan.',
 ('Viktiga funktioner:',[
  'Ladda upp och ladda ned filer och mappar till och från MEGA-molnet.','Synkronisera lokala kataloger med molnet.','Få fjärråtkomst till och bläddra i MEGA-kataloger med kommandon.','Dela filer via offentliga länkar.','Hantera konton och sessioner.'],'-'),
 'MEGAcmd har också ett interaktivt läge och kan användas i skript för att automatisera uppgifter i miljöer utan grafiskt gränssnitt. Det är ett kraftfullt verktyg för avancerade användare som vill integrera MEGA i sitt terminalarbete.',
 'Starta servern med kommandot mega-cmd-server & och logga in med mega-login <login> <password>.',
 'Mer detaljerade anvisningar finns i /usr/share/doc/megacmd/README.Debian.']),
'weechat-plugins':('Snabb och lättviktig utbyggbar chattklient – insticksmoduler',[
 'WeeChat (Wee Enhanced Environment for Chat) är en snabb och lättviktig chattklient för många operativsystem. Allt kan göras med tangentbordet.',
 ('Det här paketet innehåller insticksmoduler som utökar WeeChat. För närvarande ingår:',[
  'Skripthanterare','Stavningskontroll (med aspell)','FIFO-rör för fjärrstyrning','Relay (IRC-proxy och WeeChat-protokoll)','Trigger','Indikering när någon skriver'],'-')]),
'libteam5':('bibliotek för kommunikation med kärnmodulen Netlink',[
 'Libteam är ett bibliotek för kommunikation med kärnmodulen Netlink. Det används av `teamd`.',
 ('Libteam kan gruppera flera nätverksgränssnitt (NIC:ar eller portar) på OSI-lager 2 (datalänklagret) till ett enda virtuellt nätverksgränssnitt. Detta kallas bland annat kanalbindning, Ethernetbindning, kanalgruppering eller länkaggregation. Linuxkärnans bindningsdrivrutin har redan denna funktion, men libteam i användarutrymmet har därutöver:',[
  'Lastbalansering för LACP-stöd','Länkövervakning med NS/NA (IPV6)','Portprioritering och kvarhållning av portval (utökning av alternativet ”primary”)','Separata inställningar för länkövervakning per port']),
 'Libteam kräver Linuxkärna 3.3 eller senare.']),
'libsquashfs1':('Ny verktygsuppsättning för SquashFS-avbildningar – delat bibliotek',[
 'SquashFS är ett starkt komprimerat skrivskyddat filsystem för Linux, optimerat för liten storlek och hög packningstäthet. Det används ofta i inbyggda system och startbara livemedier.',
 'SquashFS stöder flera komprimeringsformat, till exempel zstd, xz, zlib och lzo, för både data och metadata. Det har funktioner som förväntas av populära filsystem, bland annat utökade attribut och stöd för NFS-export.',
 ('Som namnet antyder är detta inte de ursprungliga verktygen för SquashFS i användarutrymmet. Paketet skiljer sig från originalet främst genom:',[
  'Reproducerbara SquashFS-avbildningar, alltså deterministisk paketering utan lokala tidsstämplar.','En fillista liknande Linux `gen_init_cpio` för detaljerad styrning av filsystemets innehåll, behörigheter och ägare utan att behöva återskapa filsystemet, särskilt behörigheterna, lokalt.','Stöd för filer med SELinux-kontexter (se selabel_file(5)) för att skapa SELinux-etiketter.'],'-'),
 'Det här paketet innehåller de C-bibliotek som behövs för att köra program som använder biblioteket squashfs-tools-ng.']),
'partimage':('säkerhetskopiera partitioner till komprimerade avbildningsfiler',[
 ('Partition Image är ett verktyg för att skapa avbildningar av partitioner. Det stöder följande filsystem:',[
  'Ext2/3, standard i Linux','ReiserFS, ett journalförande och kraftfullt filsystem','FAT16/32, filsystem för DOS och Windows','HPFS, filsystem för IBM OS/2','JFS, ett journalförande filsystem från IBM som används i AIX','XFS, ett annat journalförande och effektivt filsystem från SGI som används i Irix','UFS (beta), Unix-filsystem','HFS (beta), Mac OS-filsystem','NTFS (experimentellt), filsystem för Windows NT, 2000 och XP']),
 'Därmed kan ett helt Linux- eller Windows-system sparas i ett enda steg. Om ett problem uppstår, till exempel virus, krasch eller fel, kan systemet återställas på några minuter med startfunktion och filer i fungerande skick.',
 'Det är särskilt användbart när samma program ska installeras på många datorer: installera på en dator, skapa en avbildning och återställ den på de andra.']),
'x2goserver-printing':('X2Go Server (utskriftsstöd)',[
 ('X2Go är en serverbaserad datormiljö med:',[
  'Återupptagning av sessioner','Stöd för låg bandbredd','Sessionsförmedling','Montering av masslagring på klientsidan','Utskrifter på klientsidan','Ljudstöd','Autentisering med smartkort och USB-minne'],'-'),
 'Paketet X2Go Server printing tillhandahåller utskriftsstöd på klientsidan för X2Go.',
 'Det måste installeras på X2Go-servrar som ska kunna vidarebefordra X2Go-utskriftsjobb till X2Go-klienten.',
 'Paketet samverkar med CUPS-bakänden cups-x2go. Om CUPS-servern och X2Go-servern körs på olika datorer ska detta paket installeras på X2Go-servern och cups-x2go på CUPS-servern.']),
'rmlint':('Mycket snabbt verktyg för att rensa filsystemet',[
 'rmlint hittar sådant som slösar diskutrymme och andra fel i filsystemet och erbjuder sig att ta bort dem.',
 ('Det kan hitta:',[
  'Dubbletter av filer och kataloger.','Binärfiler som inte har strippats.','Trasiga symboliska länkar.','Tomma filer.','Rekursivt tomma kataloger.','Filer med ogiltigt användar- eller grupp-ID.']),
 ('Viktiga funktioner:',[
  'Mycket snabbt.','Flexibla och enkla kommandoradsalternativ.','Flera valbara hashfunktioner för hashbaserad upptäckt av dubbletter.','Möjlighet till exakt bytevis jämförelse, som bara är något långsammare.','Många alternativ för utdata.','Kan spara tidpunkten för senaste körningen och bara genomsöka nya filer nästa gång.','Många alternativ för att välja och prioritera original.','Kan hantera mycket stora filmängder, även miljontals filer.','Färgrik förloppsindikator.'])]),
}

PARTIMAGE_TAIL='Endast använda block kopieras till en avbildningsfil. Filen kan komprimeras med GZIP eller BZIP2 för att spara diskutrymme och delas upp i flera filer för kopiering till flyttbara medier, till exempel ZIP, eller för bränning på CD-R.'

def build():
 source={r['package']:r for r in json.loads((ROOT/'DDTP-fallback-structured-advisory-002.json').read_text())}
 result=[]
 for name,(short,sections) in CORRECTIONS.items():
  row=source[name]
  parts=[listing(*s) if isinstance(s,tuple) else para(s) for s in sections]
  if name=='partimage':parts[0]+='\n'+para(PARTIMAGE_TAIL)
  if name=='megacmd':
   parts[3]=para('Starta MEGAcmd-servern med:')+'\n   mega-cmd-server &\n'+para('och logga in med:')+'\n   mega-login <login> <password>'
  long='\n .\n'.join(parts)
  issues=structure_issues(row['original_long'],long)
  if issues:raise ValueError(f'{name}: {issues}')
  item=dict(row,local_short=short,local_paragraphs=parts,candidate_short=short,
   candidate_long=long,structured_candidate_long=long,
   structured_source_sha256=row['source_sha256'],structured_candidate_sha256=sha(short,long),
   language_checked=True,second_pass_checked=False,advisory_only=True,
   provenance='manual English-Swedish correction of exact signed fallback; independent review pending')
  result.append(item)
 return result
if __name__=='__main__':
 out=ROOT/'DDTP-fallback-structured-reviewed-004-v3.json'
 rows=build();out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(out,len(rows))
