### English catalog — the complete fallback every other language falls
### back to per message. Keys are grouped by surface: tray- (tray menu and
### title), rail-, live-, mic-, sc-, set- and fr- (the window: its side bar,
### Live and its last 10 seconds, Shortcuts, Settings and First run), notify- (desktop
### notifications). Diagnostics, logs and CLI output are not localized on
### purpose: bug reports must be readable upstream.

## Tray icon title and menu

# "HushMic" is the product name — keep it as-is in every language (only
# the parenthesized state words translate). Numbers throughout the catalog
# ($secs, $db) arrive preformatted with a period decimal separator; the
# format is fixed, translate the words around them.
tray-title = HushMic
tray-title-bypass = HushMic (bulleravstängning)
tray-title-muted = HushMic (muterad)
tray-title-attention = HushMic (behöver uppmärksamhet)
tray-title-light = HushMic (ljusmodell)
tray-title-unfiltered = HushMic (bullerdämpning pausad)

# The status line on top of the menu, shown only when something is unusual.
tray-status-attention = Behöver uppmärksammas
tray-status-reconnecting = Återansluter…
# $device is the microphone's display name, e.g. "RODE NT-USB unplugged".
tray-status-unplugged = Oansluten { $device }
# Another microphone ($standin) stands in, so calls stay clean.
tray-status-standin = { $device } oansluten · med { $standin }
# An app uses HushMic and the microphone ($mic, its name) sends no sound.
tray-status-silent = Inget ljud från { $mic }
# The tray icon's tooltip: "HushMic: on · Zoom · Jabra headset" ($state is
# one of the words below; the apps and the microphone follow, joined by " · ").
tray-tip = HushMic: { $state }
tray-tip-on = och
tray-tip-off = Stäng av
tray-tip-muted = ljudet avstängt
tray-tip-bypass = Avstängning av buller
tray-tip-unfiltered = bullerdämpning pausad för tillfället
tray-tip-attention = behöver uppmärksammas
# The engine fell back after CPU pressure: to the light model, or to no
# model at all (the microphone still works, without noise suppression).
tray-status-light = Använder Light tills vidare
tray-status-unfiltered = Bullerdämpande pausat för tillfället
# Files on the Files page being cleaned (or waiting their turn).
tray-status-cleaning = { $count ->
        [one] Rensar 1 fil…
       *[other] Rensar { $count } filer…
    }

tray-open = Öppna HushMic

tray-mode-suppress = Bullerdämpning
tray-mode-bypass = Bullerdämpning
tray-mode-mute = Stäng av ljudet
tray-mode-off = Stäng av HushMic

tray-microphone = Mikrofoner
tray-system-default = Förvalt system
# What "System default" stands for right now, e.g.
# "System default (Built-in Audio)".
tray-system-default-named = Förvalt system ({ $device })
# The chosen microphone while it is not plugged in, e.g.
# "RODE NT-USB · unplugged".
tray-mic-absent = { $device } · frånkopplad

tray-strength-menu = Styrka
tray-strength-gentle = Försiktigt.
tray-strength-medium = Medel
tray-strength-strong = Stark
tray-strength-maximum = Högst

tray-quit-hushmic = Avsluta HushMic

## The window: the rail and the pages (Live, Files, Shortcuts, Settings
## with About, First run). Every heading and caption wraps greedily, so
## keep sentences plain; the Live header's second lines must fit one line
## at the window's minimum width (about 40 English characters). "HushMic" is the product
## name: keep it as-is.

# The rail: the page links, the state words for the Mark and the More menu.
# The page list's name for screen readers.
rail-sections = Avdelningar
rail-live = Live
# The page for HushMic Speakers, the output that cleans what apps play.
rail-speakers = Högtalare
rail-files = Filer
rail-settings = Inställningar
rail-more = Fler
rail-turn-off = Stäng av HushMic
rail-quit = Avsluta HushMic
# The line under Turn off HushMic in the More menu: how it differs from
# Quit HushMic. -tray while HushMic has a tray icon, -running without.
rail-turn-off-about-tray = Håller HushMic i brickan
rail-turn-off-about-running = Håller HushMic igång
# The More menu's keyboard shortcut, at the right of Quit HushMic: the
# keys as this desktop names them.
rail-quit-key = Ctrl+Q
# Quit asks first while an app is using HushMic or files clean (Ctrl+Q,
# More › Quit HushMic, the tray's Quit): one sheet over the page. Its body
# starts with who uses HushMic (fr-apps-using, live-sub-apps-two, …).
quit-ask-title = Avsluta HushMic?
# $count is the number of apps using HushMic.
quit-ask-body = { $count ->
        [one] När du avslutar tas HushMic-mikrofonen bort från appen. Samtalet hör då din mikrofon direkt, med bakgrundsljudet.
       *[other] När du avslutar tas HushMic-mikrofonen bort från apparna. De hör då din mikrofon direkt, med bakgrundsljudet.
    }
# More › Turn off HushMic, or Off in the tray, while an app is using
# HushMic: the same sheet. Its body starts with who uses HushMic.
off-ask-title = Stäng av HushMic?
# $count is the number of apps using HushMic.
off-ask-body = { $count ->
        [one] När du stänger av tas HushMic-mikrofonen bort från appen. Samtalet hör då din mikrofon direkt, med bakgrundsljudet.
       *[other] När du stänger av tas HushMic-mikrofonen bort från apparna. De hör då din mikrofon direkt, med bakgrundsljudet.
    }
off-ask-turn-off = Stäng av
# The last line of the Quit and Turn off questions: how the two differ.
# -tray while HushMic has a tray icon, -running without.
quit-ask-means = Avsluta stänger HushMic helt.
off-ask-means-tray = Om du stänger av HushMic ligger det kvar i systemfältet så att du kan slå på det igen.
off-ask-means-running = Om du stänger av HushMic fortsätter det att köras så att du kan slå på det igen.
# $count is the number of files Quit would stop; files-sub-quit follows.
quit-ask-files = { $count ->
        [one] 1 fil rensas fortfarande.
       *[other] { $count } filer rensas fortfarande.
    }
quit-ask-quit = Avsluta
quit-ask-cancel = Avbryt
# The state in one short word: the rail's Mark names it in its tooltip and
# for screen readers (rail-mark-name below).
pill-on = På
pill-bypass = Bullerdämpning
pill-muted = Ljudet avstängt
pill-off = Stäng av
pill-starting = Börjar
pill-reconnecting = Återuppkoppling
pill-unfiltered = Pausad
pill-stopped = Stoppad
# The rail's Mark: tooltip and screen-reader name; $state is one of the
# words above.
rail-mark-name = HushMic: { $state }
mark-needs-attention = HushMic behöver tillsyn
# Launch: shown under the Mark while HushMic starts with the window open.
launch-starting = Börjar…

# Live: the header says HushMic's state alone. The live-sub-* lines are
# the lines of the notice under the controls, what stands in an empty
# lane of the picture, the picture's name and Quit's question.
live-title-on = Ta bort bakgrundsljud.
live-title-ready = Färdiga.
# No app records HushMic (Live still shows the microphone).
live-sub-no-app = Ingen app använder HushMic just nu.
# Who records HushMic (one app: fr-apps-using). $app1 and $app2 are app
# names.
live-sub-apps-two = { $app1 } och { $app2 } använder HushMic.
# $count is a number, 3 or more.
live-sub-apps-many = { $count } appar använder HushMic.
# $mic is the microphone's name, e.g. "RODE NT-USB".
live-title-silent = Inget ljud från { $mic }.
# The same title when the microphone’s name doesn’t fit on its line (the notice names it).
live-title-silent-plain = Inget ljud från din mikrofon.
# The title while the chosen microphone ($mic) is unplugged and HushMic
# uses $device meanwhile.
live-title-fallback = Använda { $device }. { $mic } är urkopplad.
# The same title when the microphone’s name doesn’t fit on its line (the notice names it).
live-title-fallback-plain = Använder en annan mikrofon.
# Live's notice about a silent microphone, with the link under it
# (Choose a microphone).
live-sub-silent = Kolla att det är på.
live-title-bypass = Bullerdämpningen är avstängd.
live-sub-bypass = Appar hör din råa mikrofon.
live-title-muted = Mutad.
live-sub-muted = Appar som använder HushMic hör tystnad.
# Muted while an app records the microphone itself, not HushMic's: $apps
# names them (one app's name, notify-apps-two or notify-apps-many), $count
# is how many.
live-sub-muted-direct = { $count ->
        [one] { $apps } använder din mikrofon direkt och hör dig fortfarande.
       *[other] { $apps } använder din mikrofon direkt och hör dig fortfarande.
    }
live-title-unfiltered = Bullerdämpningen har stannat för tillfället.
live-title-starting = Börjar.
live-sub-starting = Ansluter till din mikrofon…
live-title-reconnecting = Återansluter.
live-sub-reconnecting = Ställer in mikrofonen igen…
# In the microphone's lane where HushMic can't listen along (a PipeWire
# too old for it): there is no picture of the sound.
live-sub-no-picture = Ingen bild med denna PipeWire-version. Bullerdämpning fungerar som vanligt.
live-title-off = -HushMic är avstängd.
# HushMic can't work (PipeWire unreachable, its microphone down).
live-title-stopped = Bullerdämpningen stoppas.
# The tooltip of the header's controls, disabled while HushMic is stopped.
live-stopped-tip = HushMic är stoppad.
# For 4 seconds after HushMic got its microphone back after a failure.
live-title-running-again = Springa igen.
# Live's notice while the HushMic microphone keeps restarting.
live-flapping-lead = HushMic startar om sin mikrofon.
live-flapping-body = Ljudinställningen kan vara instabil.
live-sub-off = Appar kan använda HushMic när den är på.
live-mute = Stäng av ljudet
# The Mute button while pressed: the microphone is muted now.
live-muted = Ljudet avstängt
# The lower lane's caption while muted, after "What apps hear".
live-apps-muted = Inget, stum.
# After the app's name in the lower lane's caption while apps hear the
# microphone as it is (noise suppression off, or stepped down to nothing).
live-apps-unfiltered = { $apps } · ofiltrerat
live-apps-unfiltered-none = Ofiltrerad
live-unmute = Ta bort
live-switch = Bullerdämpning
live-turn-on = Sätt på HushMic
# First run's picture name for screen readers, per state.
live-pic-on = HushMic tar bort bakgrundsljud för dina appar.
live-pic-ready = HushMic är klar. Ingen app använder den.
live-pic-bypass = Bullerdämpningen är avstängd: appar hör din råa mikrofon.
live-pic-unfiltered = Bullerdämpning pausas för tillfället: appar hör din mikrofon som den är.
live-pic-muted = Muted: appar som använder HushMic hör tystnad.
# Live's picture name for screen readers, per state; the header's line
# about the apps follows it.
live-pic-live = Din mikrofon genom HushMic, direkt.
live-pic-live-bypass = Bullerdämpningen är avstängd: din råa mikrofon, live.
live-pic-live-unfiltered = Bullerdämpning pausas för tillfället: din mikrofon som den är, live.
live-pic-live-muted = Muted: din mikrofon, live; appar hör tystnad.
live-pic-starting = HushMic börjar.
live-pic-off = -HushMic är avstängd.
# The Live picture's description for screen readers: the microphone named
# beside its upper lane. { $mic } is the microphone's name.
live-pic-mic = Mikrofon: { $mic }
# Beside the lower lane's label: the apps' names, or these.
live-app-none = Ingen app just nu
live-app-anon = En app
# That place holds two short names, or the
# first name and how many more ("Zoom +3").
live-app-two = { $app1 }, { $app2 }
live-app-more = { $app } + { $count }
# Every app using HushMic: the label's tooltip, and the picture's name
# for screen readers from three apps on. $apps is the names with commas.
live-apps-all = Använda HushMic: { $apps }
# The picture's two lanes: the microphone (live-microphone) above, and
# under it what HushMic passes on.
live-apps-hear = Vad appar hör
# On the lane a replay plays right now.
live-lane-playing = Spelande

# Speakers: its Status card (the eyebrow is set in capitals by the
# window), and its quiet line when nothing needs attention.
live-status = Status
live-status-ok = Inget behöver din uppmärksamhet.
# PipeWire can't be reached: the lead runs into the body in one sentence.
live-status-pipewire-lead = HushMic kan inte nå PipeWire,
live-status-pipewire-body = Ljudsystemet den fungerar med.
# HushMic's microphone is down: Live's notice says this short, with Try again and
# Copy diagnostics under it (first run's block says live-down-body).
live-status-down-body = HushMic försöker hela tiden.
live-microphone = Mikrofoner
live-system-default = Förvalt system
# The second and later of two devices or apps with one name.
name-repeat = { $name } ({ $n })
# $device: the device the system default is now, e.g. "Built-in Audio".
live-system-default-now = Nu: { $device }
live-mic-unplugged-note = Oansluten · med { $device }
# A microphone in the list that is not plugged in.
live-mic-unplugged = Oansluten
# The microphone list's tooltip on Live.
live-mic-remembered = Styrkan kommer man ihåg för varje mikrofon.
live-mic-unplugged-title = { $mic } är urkopplad.
live-mic-unplugged-body = Använda { $device } tills det är tillbaka.
live-mic-absent-title = { $mic } är urkopplad.
# The same title when the microphone’s name doesn’t fit on its line (the notice names it).
live-mic-absent-title-plain = Din mikrofon är urkopplad.
live-mic-absent-body = Koppla in den igen eller välj en annan mikrofon.
# A link under a notice.
live-mic-choose = Välj en mikrofon
# HushMic restarted its microphone three times, and PipeWire still
# connects nothing to it. $mic is the microphone’s name; the notice has
# the link Choose a microphone under these words.
live-mic-stuck-title = { $mic } är inte ansluten.
# The same title when the microphone’s name doesn’t fit on its line (the notice names it).
live-mic-stuck-title-plain = Din mikrofon är inte ansluten.
live-mic-stuck-body = Koppla ur den och sätt tillbaka den.
live-mic-rerouted-title = En annan app tar hela tiden mikrofonen.
# The same title where it doesn’t fit on its line.
live-mic-rerouted-title-plain = En annan app tar din mikrofon.
live-mic-rerouted-body = I EasyEffects, stäng av Process All Input Streams, eller utesluta hyshmic_input från det.
live-strength = Styrka
# The first step of Live's noise suppression control, before the four
# strengths: apps hear the raw microphone.
live-strength-off = Stäng av
strength-gentle = Försiktigt.
strength-medium = Medel
strength-strong = Stark
strength-maximum = Högst
strength-custom = Anpassad
# What each strength does: its tooltip on Live.
live-strength-gentle = Det mesta av rummets ljud stannar kvar.
live-strength-medium = Det är tystare, men lite ljud stannar.
live-strength-strong = Det mesta av oljudet är borta.
# Maximum, on Live, Speakers and Files alike: the pauses between words go
# silent (the room tone goes too), which a listener notices.
live-strength-maximum = Tar bort så mycket ljud som möjligt. pauserna mellan orden blir tyst.
live-strength-custom = Anpassad styrka från kommandoraden. Välj ett steg för att ersätta den.
# Added to a strength's tooltip while noise suppression (or HushMic) is off.
live-strength-applies = Gäller när bullerdämpningen är på.
# Read out by screen readers when the strength changed without a pick in
# the window (another microphone's settings took over, the tray, the
# command line). $strength is the step's name (Maximum), $mic the
# microphone the settings belong to, $caption what the step does.
live-strength-told-for = Styrka { $strength }, inställningen för { $mic }. { $caption }
live-strength-told = Styrka { $strength } . { $caption }
model-quality = Kvalitet
model-light = Ljus
live-light-now-title = Använder ljus för tillfället.
live-light-now-body = Din dator är upptagen.
live-busy-title = Din dator är för upptagen för bullerdämpning.
live-busy-body = HushMic plockar upp igen av sig själv.
live-always-light = Använd alltid Ljus

# Live: the page when HushMic cannot work at all.
live-pipewire-title = HushMic kan inte nå PipeWire.
live-pipewire-body = PipeWire är ljudsystemet HushMic arbetar med. HushMic behöver det körs, med dess kommandorad verktyg.
live-down-title = HushMic-mikrofonen är inte igång.
live-down-body = Om det inte kommer tillbaka visar diagnostiken vad som saknas.
live-try-again = Försök igen.
copy-diagnostics = Kopiera diagnostik
copy-diagnostics-busy = Samlar…
copy-diagnostics-done = Kopierad
live-troubleshooting = Felsökningsguide

# Live: the last 10 seconds (a row under the picture: Replay and the hold
# button, and under them one line when there is something to say).
# The row's name for screen readers.
live-replay-group = De sista 10 sekunderna
# The picture's name for screen readers while a replay plays: the take
# stands still with a playhead, and one of its lanes is heard.
live-pic-replay = De senaste 10 sekunderna, spelar genom HushMic.
live-pic-replay-original = De sista 10 sekunderna, spela upp din originalmikrofon.
# Replay's tooltip: the two join as one.
mic-st-listening-lead = HushMic håller de sista 10 sekunderna medan Live är öppet.
# Replay and Hold's tooltip while they are off with no take yet (Live was
# just opened again).
mic-no-take-tip = Inget att spela upp än. Live håller de senaste 10 sekunderna medan det är öppet.
mic-st-listening-body = Inget sparas.
# Replay is disabled until the take is long enough: its button fills.
mic-st-collecting = Samlar in de senaste 10 sekunderna…
mic-st-off = Replay fungerar medan HushMic är på.
mic-st-pipewire = Replay fungerar igen när PipeWire är tillbaka.
mic-st-down = Replay fungerar igen när HushMic-mikrofonen är tillbaka.
mic-st-old-pipewire = Replay behöver en nyare PipeWire.
# A replay loops until Stop (Stop's tooltip).
mic-title-replaying = - Jag upprepar.
# Speakers, while its hold plays the original.
mic-sub-holding = Låt höra HushMic igen.
# After a tap of the hold button: the original stays on.
mic-sub-latched = Tryck igen för att höra HushMic.
# After a sequential take's button chose the original (mic-sub-latched
# follows).
mic-st-seq-chosen = Återspel spelar din ursprungliga mikrofon.
mic-sub-connecting = De sista 10 sekunderna börjar när HushMic hör din mikrofon.
mic-sub-old-pipewire = Bullerdämpning fungerar som vanligt.
mic-note-changed-lead = Dina inställningar har ändrats.
mic-note-changed-body = Så de senaste 10 sekunderna börjar om.
mic-note-sequential-lead = Samma ögonblick byte är inte möjligt för detta tag.
mic-note-sequential-body = Varje sida spelar från början.
mic-warn-playback = HushMic kunde inte spela take.
mic-warn-capture = Mikrofonen stannade ett ögonblick och lyssnade igen.
# Replay's tooltip while the microphone has been silent for 3 s
# (the last 10 seconds may still hold speech, so it never says "none").
mic-take-empty = Replay väntar på ljud från din mikrofon.
# The level beside Live's strength, named for screen readers ("Level
# Sounds good"); a level that needs attention adds a notice.
mic-level = Nivå
mic-level-quiet-note = Mycket tyst.
mic-level-loud-note = För högt.
mic-level-quiet-advice = Öka inmatningsvolymen i dina ljudinställningar.
mic-level-loud-advice = Sänk inmatningsvolymen i dina ljudinställningar.
mic-replay = Spela upp de senaste 10 sekunderna
# The same button where the row is too narrow for the sentence; the
# sentence stays its tooltip and its name for screen readers.
live-replay-short = Uppspelning 10 s
mic-stop = Sluta
mic-hold = Håll för att höra originalet
# The hold button's description for screen readers: a tap keeps the
# original on, a hold compares while held.
mic-hold-desc = Tryck för att byta, håll för att jämföra.
mic-hold-space = Rymden gör samma sak från var som helst på sidan.
# The button for a take that can't switch at the same moment: it picks the
# side Replay plays.
mic-hold-seq = Hör originalet
mic-hold-seq-desc = Tryck för att byta sida. Varje sida spelas från början.

# Speakers: HushMic Speakers is an output device. What an app plays
# through it reaches the real speakers or headphones with the background
# noise removed (the other side of a call, a video). "Speaker cleaning" is
# the feature's name on its switch. The header says its state alone.
speakers-title-off = Högtalarstädningen är avstängd.
speakers-title-on = Ta bort ljud från vad du hör.
# On, and no app plays through HushMic Speakers yet.
speakers-title-ready = Färdiga.
# While "Hold to hear the original" is held or latched: the sound plays
# without cleaning.
speakers-title-holding = Jag spelar originalet.
# $output is the chosen output's name, e.g. "USB Headset".
speakers-title-unplugged = { $output } är urkopplad.
# The same title when the output’s name doesn’t fit on its line.
speakers-title-unplugged-plain = Din utgång är urkopplad.
speakers-title-paused = Högtalarstädning pausad för tillfället.
speakers-title-stopped = Högtalarstädningen är stoppad.
speakers-switch = Rengöring av högtalarna
speakers-switch-desc = Lägger till HushMic-högtalare i dina utdata medan den är på.
# The line at the top of the page: what it does, then how to use it.
speakers-about = Rengör ljud apps spela, som andra sidan av ett samtal.
speakers-route = Välj HushMic-högtalare som utgång i appen, eller i systemets ljudinställningar.
speakers-hold-desc = Tryck för att byta, håll för att jämföra, på vad spelar nu.
speakers-hold-off-tip = Fungerar medan högtalarrengöringen är på.
# The three cards. The eyebrows are set in capitals by the window.
speakers-output = Utmatning
speakers-play-to = Spela till
# $device: the output the system default is now, e.g. "Built-in Audio".
speakers-unplugged-note = Oansluten · uppspelning på { $device }
# System default while HushMic Speakers itself is the system output: it
# plays on the real output ($device) that was the system output before.
speakers-system-default-self = Spel på { $device } : HushMic högtalare är systemets utdata
speakers-delay = Ljudet anländer ca 90 ms senare än utan städning.
speakers-cleaning = Rengöring
# The strength caption while the cleaner does not run: the switch is
# off, HushMic is off, it is starting, or it can't run now.
speakers-strength-applies = Gäller när högtalarrengöringen är på.
speakers-strength-hushmic-off = Det här gäller när man slår på den.
speakers-strength-starting = Gäller så snart högtalarrengöring har påbörjats.
speakers-strength-down = Gäller en gång högtalarrengöring körs igen.
# Who plays through HushMic Speakers. $app, $app1, $app2 are app names.
speakers-playing-one = { $app } spelar här.
speakers-playing-anon = En app spelar här.
speakers-playing-two = { $app1 } och { $app2 } spelar här.
# $count is a number, 3 or more.
speakers-playing-many = { $count } appar spelas här.
speakers-playing-none = Ingen app spelar här än.
# Every app playing here: the line's tooltip and its name for screen
# readers from three apps on. $apps is the names with commas.
speakers-playing-all = Spela här: { $apps }
# Problems in the Status card: the lead runs into the body.
# The original plays (held or latched); the body says how to get the
# cleaning back (mic-sub-holding or mic-sub-latched).
speakers-holding-lead = Spela original, utan städning.
speakers-down-lead = HushMic-högtalare kan inte börja.
# $output: the chosen output; $device: where the sound plays meanwhile.
speakers-unplugged-lead = { $output } är urkopplad.
speakers-unplugged-body = Spela på { $device } tills det är tillbaka.
speakers-choose-output = Välj en utmatning
# An app a restart of HushMic Speakers left on another output (it plays
# there uncleaned); one line per app. $app is its name, or "An app".
speakers-left-lead = { $app } lämnade HushMic-högtalare när den startades om.
speakers-left-body = Välj ut HushMic-högtalare igen.
speakers-busy-lead = Din dator är för upptagen för högtalarrengöring.
speakers-busy-body = Ljud spelar som det är för tillfället.
speakers-default-lead = HushMic-högtalare är din systemutmatning.
speakers-default-body = Allt du hör städas och anländer ca 90 ms senare, spel och musik också.

# Files: clean a recording (audio or video) with HushMic. One pass cleans
# each file; the strength, the hold and Save are mixes of that pass and the
# original, so nothing is cleaned again. The header is the title alone;
# what to do about a problem (files-help-*) is its row's tooltip.
files-title-empty = Rensa en fil.
# "Save all and quit" was chosen: the page's title until HushMic quits,
# with Cancel beside it
files-title-quitting = { $count ->
        [0] HushMic avslutas.
        [one] HushMic avslutas när 1 fil har sparats.
       *[other] HushMic avslutas när { $count } filer har sparats.
    }
files-quit-cancel = Avbryt
files-title-drag = Släpp för att rengöra dem.
# $ext is the file's extension without the dot, e.g. "wma".
files-title-format = HushMic öppnar inte. { $ext }-filer.
files-help-format = De flesta andra ljud- och videofiler fungerar.
files-title-no-space = Det finns inte tillräckligt med utrymme på disketten.
files-help-no-space = Frigör lite utrymme, eller spara det någon annanstans.
# $name is the file's name, e.g. "interview.m4a".
files-title-moved = { $name } flyttades.
files-help-moved = Den flyttades medan den städades.
# The original moved after it was cleaned, before Save wrote its copy.
files-help-moved-save = Den rörde sig innan den räddades.
# A Save that failed: the file is cleaned, only its saving didn't happen.
# $folder is the folder's name, e.g. "Cleaned".
files-title-no-write = Kan inte skriva till { $folder }.
files-help-no-write = Det var inte sparat. Välj en annan katalog, eller tillåta att skriva till den här.
# $format is the output's format, e.g. "M4A".
files-title-save-encode = Kunde inte skriva { $format }- filen.
# The encoder (ffmpeg) refused to write this format; trying again can't
# help. $why is ffmpeg's own reason, in English.
files-help-save-encode-why = { $why }. Ingenting sparades.
files-help-save-encode = ffmpeg kunde inte skriva detta format. Ingenting sparades.
files-help-save-again = Försök att rädda igen.
files-title-save-read = Kunde inte läsa originalet.
files-help-save-read = { $name } kunde inte läsas igen för att spara den. Kontrollera att den öppnas i en annan app.
# A Save that failed for a reason only the system names. $name is the
# file's name; $why is the system's short reason, e.g. "Input/output
# error" (only in the row's tooltip).
files-title-save-failed = Kunde inte spara { $name }.
files-help-save-failed = { $why }. Inget sparades. Försök att spara igen.
# Found as the file is added. $name is the file's name.
files-title-incomplete = { $name } är ofullständig.
files-help-incomplete = Den här filen är ofullständig (inspelningen var troligen avskuren).
files-row-incomplete = Ofullständigt
files-title-not-media = Inte en inspelning: { $name }
# A file with a recording's name (.wav, .mp4) whose bytes aren't one.
files-title-broken = Kan inte läsa den här filen.
files-help-broken = Den kan vara skadad eller ofullständig.
files-row-broken = Kan inte läsas
files-help-not-media = Detta är inte en ljud-eller videofil.
files-row-not-media = Inte ljud eller video
files-title-empty-file = { $name } är tom.
files-help-empty = Det finns inget i den (0 byte).
files-title-unreadable = HushMic kan inte läsa { $name } .
files-help-unreadable = Kontrollera att den öppnas i en annan app och välj sedan den igen.
files-title-no-sound = Den här videon har inget ljudspår.
files-help-no-sound = Det finns inget i den att städa.
files-title-silent = Det finns inget ljud i den här filen.
files-help-silent = Det är tyst hela vägen igenom.
files-title-engine = Städmaskinen startade inte.
files-help-engine = Försök igen om ett ögonblick.
# A pass that stopped (an error of its own, or its process ended).
files-title-stopped = Städningen slutade före slutet.
files-help-stopped = Försök igen.
# The second stop in a row.
files-help-stopped-again = Starta om HushMic och försök en gång till.
# $gb is a number of gigabytes with one decimal, e.g. "0.3".
files-title-cache = Rengöring den här filen behöver om { $gb } GB gratis.
files-help-cache = Den används medan filen är öppen. Frigör lite utrymme, försök sedan igen.
# $name is the file's name, e.g. "interview.m4a".
files-title-damaged = Del av { $name } är skadad.
# $time is a length, e.g. "3:12".
files-help-damaged = HushMic kan rengöra den första { $time } .
# The figure's button for the next step.
files-try-again = Försök igen.
files-clean-first = Rengör den första { $time }
files-title-original = Du hör originalet.
files-title-original-on = Originalet är på.
files-title-caught-up = Städa framåt…
# The player caught up with a pass that gets no CPU (a busy computer).
files-title-caught-up-stalled = Väntar på att städan ska hinna ikapp.
files-title-playing = Du hör HushMic.
# $name is the cleaned file's name, e.g. "interview (cleaned).m4a".
files-title-saved = Sparad { $name } .
# Saved, then the strength changed: $strength is the one it was saved at,
# e.g. "Maximum" (strength-maximum).
files-title-saved-at = { $name } sparades på { $strength }.
files-title-saved-folder-gone = Sparad bredvid originalet: den valda katalogen är borta.
files-title-saved-folder-silent = Sparad bredvid originalet: den valda mappen svarade inte.
# $folder is a folder's short name, e.g. "Recordings/Cleaned".
files-title-saved-in = Sparad i { $folder } .
# $name is the file's name, e.g. "lecture-03.mp4".
files-title-cleaned = { $name } är rengjort.
# The row's Save button's tooltip: $name is the cleaned file's name, e.g.
# "interview (cleaned).m4a".
files-save-tip = Spara som { $name }
files-save-at-tip = Spara { $strength } som { $name }
# $name is the file's name, e.g. "lecture-03.mp4".
files-title-cleaning = Rengöring { $name } .
# $name is the file's name, e.g. "lecture-03.mp4".
files-title-waiting = { $name } väntar på sin tur.
# $other is the file that cleans meanwhile, e.g. "interview.m4a".
files-title-waiting-for = { $name } väntar på sin tur medan { $other } rensas.
# The picture, for screen readers. $name is the file's name.
files-picture = { $name } : originalet ovan, det rengjorda ljudet nedan.
# The captions of the picture's two lanes; the file's name follows the
# first, the cleaned copy's name the second.
files-lane-original = Ursprungligt
files-lane-cleaned = Rengöring
# In the two empty lanes, before the first file is added.
files-lane-original-empty = Din inspelning
files-lane-cleaned-empty = Samma inspelning, utan ljud
# Beside Play: where the file is and how long it is, e.g. "1:38 / 12:40".
files-time = { $at }/{ $total }
files-choose = Välj filer…
files-play = Uppspel
files-pause = Paus
files-position = Position i filen
# The time line's value for screen readers, e.g. "1:23 of 12:40".
files-position-value = { $at } för { $total }
# The toolbar over the list (its name for screen readers, and its word
# with no file yet); with several files, files-bar-all.
files-files = Filer
files-bar-all = Alla filer
# Under "Choose files…" with no file yet: files can also be dragged in.
files-formats = Eller släpp dem här. Ljud eller video: WAV, MP3, M4A, FLAC, Opus, MP4, MKV och mer.
files-add = Lägg till filer…
# The × on each file's row (its tooltip); files-remove-name is its name.
files-remove = Ta bort
files-remove-name = Ta bort { $name }
files-choose-again = Välj den igen…
# The strength's tooltip when there is more than one file: it is the
# selected file's, and the files added after take it.
files-every-file = För den här filen och de filer du lägger till nästa.
# Under the player at Strong, the strength Files starts at.
files-strength-strong = De flesta av ljuden är borta. Filerna börjar vid Strong för att hålla rumstonen.
# The strength's name for screen readers.
files-strength-name = Styrka, för denna fil och de filer du lägger till nästa
files-save = Spara
# A row's Save, for screen readers: $name is the cleaned file's name.
files-save-name = Spara { $name }
files-save-all = Spara alla
# Removes every file; cleaned copies already saved stay on the disk.
files-clear-all = Rensa alla
# Quit while files clean or save: the quit sheet's last sentence, and its
# safe answer.
files-sub-quit = Filer som inte sparas ännu rengörs igen när du lägger till dem nästa gång.
files-keep-cleaning = Fortsätt städa.
# The quit sheet's button while files would be lost: they are saved (each
# once cleaned), then HushMic quits.
files-save-all-and-quit = Spara alla och sluta
# A short note after a drop or a choice (a toast). $name is a file's name,
# $folder a folder's, $count how many files.
files-note-not-media = { $name } är inte en ljud-eller videofil.
# Two files: $a and $b are their names.
files-note-not-media-two = { $a } och { $b } är inte ljud- eller videofiler.
# More: $names is the first two, e.g. "notes.txt, list.pdf", and $count how
# many others.
files-note-not-media-many = { $names } och { $count ->
        [one] 1 till
       *[other] { $count } till
    } är inte ljud- eller videofiler.
files-note-already = { $name } finns redan i listan.
files-note-already-many = { $count ->
        [one] 1 fil finns redan i listan.
       *[other] { $count } filer finns redan i listan.
    }
# A file whose name says HushMic cleaned it already: added all the same.
files-note-cleaned = { $name } ser redan rengjord ut. Det är rengöras igen.
files-note-empty-folder = { $folder } har inga ljud- eller videofiler.
files-note-skipped-cleaned = Lämnade ut { $name } : det är den rengjorda kopian av en fil i droppet.
files-note-skipped-cleaned-many = Lämnade ut { $count } städade kopior av filer i drop.
files-note-capped = Tillagd de första { $count }-filerna.
# The toast after Clear all, with an Undo button for a few seconds.
files-cleared = { $count ->
        [one] 1 fil rensad
       *[other] { $count } filer rensade
    }
files-undo = Ångra
# The toast after a row's × on a file not saved yet (with Undo). $name is
# the file's name.
files-removed = { $name } bort
# Quit while cleaned files aren't saved: before files-sub-quit. $count is
# how many.
files-quit-unsaved = { $count ->
        [one] 1 rensad fil är inte sparad.
       *[other] { $count } rensade filer är inte sparade.
    }
# $time is files-about-minutes.
files-ready-in = Färdig i { $time }
# A row's state below a minute (the row is narrow).
files-ready-under-a-minute = Redo på mindre än 1 min
# A row's tooltip when the file was read below its quality (HE-AAC sound
# without ffmpeg: only its basic layer decodes).
files-reduced-tip = Rengörs vid reducerad kvalitet. Installera ffmpeg för full kvalitet.
# A recording with more than one sound track (OBS writes one per source):
# one is cleaned (the microphone's, by its name, else the first), the
# others are kept as they are. $n is its number, $count how many there are,
# $title its name in the file (e.g. "Mic/Aux").
files-cleans-track = Rengör spår { $n } { $count }
files-cleans-track-titled = Rengör spår { $n } · { $title }, { $count }
files-tracks-copied = De andra ljudspåren hålls som de är.
# The choices of the track to clean (a menu).
files-track = Spår { $n }
files-track-titled = Spår { $n } · { $title }
# The track button's name for screen readers.
files-track-change = Ljudspåret att rengöra
files-tracks-dropped = Endast den första av { $count } ljudspår behålls. Installera ffmpeg för att hålla dem alla.
# A row being saved, before its percent ("Saving · 39 %").
files-saving = Besparing
# How far a file's cleaning (or its save) is, after its state words in the
# list: $n is a whole number from 0 to 100.
files-percent = { $n } %
# Its spaces don't break ("about 6 min" stays on one line).
files-about-minutes = om { "\u00A0" } { $n } { "\u00A0" } min
files-saves-when-cleaned = Sparar när rengöras
files-cancel = Avbryt
# A row's Cancel, for screen readers: $name is the cleaned file's name.
files-cancel-name = Avbryt spara { $name }
files-show-in-folder = Visa i korg
# A row's button for screen readers: $action is its label, $name the file's.
files-action-name = { $action } : { $name }
files-save-elsewhere = Rädda någon annanstans…
files-choose-another-folder = Välj en annan katalog…
files-save-again = Spara igen
# A file's state in its row: a label, no full stop.
files-row-cleaning = Rengöring
# Under the player while the selected file cleans, over what the strength
# does: how far (files-percent), and how long is left (files-about-minutes).
files-cleaning-left = Rengöring… { $percent } · klar i { $time }
files-cleaning-soon = Rengöring… { $percent } · klar på mindre än 1 min
files-cleaning-at = Rengöring… { $percent }
# Under the player: a file paused for a call, and how far it got; on one
# line where it fits, else its two halves (files-paused-at over
# files-continues-after-call).
files-paused-call = Pausat på { $percent } · fortsätter efter ditt samtal
files-paused-at = Pausat vid { $percent }
files-continues-after-call = Fortsätter efter ditt samtal
# Under the player: a file that stopped partway and waits its turn (another
# file was played); playing it cleans it on. Whole, or its two halves
# (files-waiting-at over files-play-to-continue). During a call,
# files-waiting-at alone.
files-waiting-play = Väntar på { $percent } · spela den för att fortsätta
files-waiting-at = Väntar på { $percent }
files-play-to-continue = Spela upp det för att fortsätta
# A cleaned or saved file's state with its own strength, e.g. "Cleaned ·
# Strong" ($strength is strength-strong and so on).
files-row-cleaned-at = Rengjort · { $strength }
files-row-saved-strength = Sparad · { $strength }
# A saved row's tooltip: the file its Save wrote, e.g. "Saved as interview (cleaned, Gentle).m4a."
files-row-saved-as = Sparad som { $name }.
# Cleaning waits while an app records HushMic on a busy computer: the
# row's short state, the whole sentence (its tooltip and the title) with
# the app's name ($app, e.g. "Zoom") or without, and the button.
files-row-yielded = Pausade för ditt samtal
files-paused-for = Pausade medan { $app } använder din mikrofon. Ditt samtal kommer först.
files-paused = Pausade medan en app använder din mikrofon. Ditt samtal kommer först.
files-clean-anyway = Städa ändå
files-row-waiting = Väntar
# A waiting file's action: it cleans before the other waiting files.
files-clean-next = Rensa nästa
# Saved at another strength than the page's now. $strength is its word,
# e.g. "Maximum" (strength-maximum).
files-row-saved-at = Sparad på { $strength }
# The row's Save at the page's strength now, e.g. "Save Strong".
files-save-at = Spara { $strength }
files-row-saves-now = Sparar nu
files-row-format = Filtypen öppnas inte här
files-row-no-space = Ej sparad: disketten är full
files-row-moved = Flyttade medan den städades
files-row-moved-save = Flyttad innan den räddades
files-row-no-write = Inte sparad: korgen kan inte skrivas
# $format is the output's format, e.g. "WAV".
files-row-save-encode = Inte sparad: { $format }- kodaren misslyckades
files-row-save-read = Ej sparad: originalet kunde inte läsas
files-row-save-failed = Inte sparad
files-row-unreadable = Kan inte läsas
# A file of 0 bytes.
files-row-empty = Tom fil
files-row-no-sound = Inget ljudspår
files-row-silent = Tyst
files-row-engine = Började inte
files-row-stopped = Stoppad före slutet
files-row-cache = Behöver { $gb } GB gratis
# $time is how much can be cleaned, $length how long the file says it is
# (files-row-damaged-at when it doesn't say).
files-row-damaged = Skadad efter { $time } för { $length }
files-row-damaged-at = Skadad efter { $time }

# Shortcuts.
sc-title = Genvägar
# The row with the button that opens the desktop's shortcut window.
sc-keys-kept = Ditt skrivbord behåller nycklarna
sc-change = Ändra genvägar
sc-setup = Ställ in genvägar
sc-open-settings = Öppna systeminställningar
sc-unavailable-title = Detta skrivbord låter inte appar registrera genvägar.
sc-unavailable-body = Lägg till dessa kommandon som egna genvägar i tangentbordets inställningar.
# Under sc-unavailable-body: what holding a key needs, then a link to the recipe.
sc-unavailable-hold = Tryck på för att prata och tryck på för att stänga behöver en key-s press och dess release bundna isär, som gunga, i3 och andra fönster chefer kan.
sc-hold-recipe = Hur man binder press och release
sc-toggle-mute = Växla ljudlös
sc-toggle-mute-desc = Tryck för att stänga av, tryck igen för att avmutera.
sc-toggle-bypass = Växla bullerdämpning
sc-toggle-bypass-desc = Tryck för att skicka din obehandlade mikrofon, tryck igen för att rengöra den.
sc-push-to-talk = Tryck på för att prata
sc-push-to-talk-desc = Din mikrofon är bara live när du håller i nyckeln.
sc-push-to-mute = Tryck på för att tysta
sc-push-to-mute-desc = Tystar mikrofonen medan du håller i nyckeln, som en hosta knapp.
sc-not-set = Inte inställd
sc-not-reported = Visas inte av skrivbordet
# Once under the rows when the desktop shows none of the keys it set.
sc-not-reported-all = Ditt skrivbord visar inte vilka tangenter det ställer in. Ändra genvägar öppnar dem.
# Where shortcuts can't be registered, push to talk and push to mute name
# the command for the key's press and the one for its release.
sc-on-press = Tryck
sc-on-release = Släpp
sc-legend-held = nyckel som innehas
sc-legend-clean = appar hör din rengjorda röst
sc-legend-raw = Rå mikrofon
sc-legend-silence = tystnad
# The legend for screen readers; $items are the four words above.
sc-legend-name = Förklaring: { $items }
sc-mute-note = Mute tystar bara HushMic mikrofonen. Appar som använder din mikrofon direkt hör fortfarande dig.

# Settings.
set-title = Inställningar
set-general = Allmänt
set-autostart = Starta HushMic när du loggar in
set-notifications = Anmälningar
set-notifications-cap = När något behöver dig, och när din mikrofon kommer tillbaka.
# Settings › Apps (round 3b: the default microphone moved here from Live).
set-apps = Appar
set-default-mic = Använd HudhMic som standardmikrofon
set-default-mic-cap = Appar som följer systemet standard sedan använda HushMic utan inställning. I andra appar, välj mikrofonen som heter HushMic.
# $device: where the user moved the system default.
set-default-released-title = HushMic är inte längre standardmikrofonen.
set-default-released-body = Appar använder nu { $device } direkt.
set-default-again = Gör det till standard igen
set-appearance = Utseende
set-appearance-system = Systemet
set-appearance-dark = Mörk
set-appearance-light = Ljus
set-sound = Bullerdämpning
set-model = Förlaga
set-model-cap = Ljus behöver mindre av er processor. HushMic kliver ner till Ljuset av sig själv när er dator är upptagen.
# A switch: the model keeps to the voice it last let through, so voices
# from farther away stay out even after the user has paused.
set-voice-hold = Håll dig på min röst
set-voice-hold-cap = Håller röster längre från mikrofonen ut, också medan du pausar. Människor bredvid dig kan låta tystare.
set-tray = Bricka
set-tray-show = Visa ikon i facket
set-tray-show-cap = Tar effekt nästa gång HushMic börjar.
set-tray-icon = Ikon för fack
set-tray-icon-cap = Auto använder enfärgad ikon på KDE och GNOME, som färgar om den för att matcha panelen, och färgikonen på andra ställen.
set-tray-icon-auto = Automatiskt
set-tray-icon-color = Färg
set-tray-icon-mono = Enfärgad
set-no-tray-title = Ingen bricka på skrivbordet.
set-no-tray-body = På GNOME, AppIndicator och KStatusNotifierItem Support förlängning lägger till en. HushMic fortsätter att köra utan det.
set-mics = Mikrofoner
set-mics-cap = Varje mikrofon behåller sin egen styrka och modell. De andra delar dessa.
# A microphone's own settings, e.g. "Maximum · Quality".
set-mic-sound = { $strength } · { $model }
set-mic-custom = Anpassad
# The microphone in use: its set-mic-sound, e.g. "Maximum · Quality · in use".
set-mic-in-use = { $sound } · för användning
set-mic-reset = Återställ
# The Reset button's name for screen readers, e.g. "Reset RODE NT-USB".
set-mic-reset-name = Återställ { $mic }
set-mics-others = Andra mikrofoner
# Settings › Files: where Save puts cleaned files.
set-files = Filer
set-files-save = Spara rengjorda filer
set-files-next = Bredvid originalet
set-files-folder = I en mapp…
set-files-next-cap = Sparad igen vid en annan styrka, kopierar namnet säger det:  på ren, Gentle).
# While the folder chooser is open, before a folder is chosen.
set-files-choosing = Välj mappen i fönstret som öppnades.
set-files-change = Ändra…
# The Change… link's name for screen readers.
set-files-change-name = Ändra mappen för rengjorda filer
# The Flatpak: no "next to the original"; the folder asked for at the first Save.
set-files-sandbox-cap = Flatpak kan bara spara i en mapp som du väljer (den första Spara frågar). Välj inspelningarna med egen mapp för att behålla varje kopia bredvid originalet.
set-files-unset = Inte valt ännu
set-files-choose = Välj…
# "In a folder…" selected, no folder chosen yet: opens the folder chooser.
set-files-choose-folder = Välj en katalog…
set-files-choose-name = Välj en mapp för rengjorda filer
# Help text under the save place, not a setting (the file manager's entry
# is named "Clean with HushMic", packaging/hushmic-clean.desktop).
set-files-open-with-help = Din filhanterare erbjuder även  på ren med hushMic på ljud- och videofiler.
set-advanced = Avancerat
set-engine = Förlaga till motor
set-engine-cap = Hur HushMic kör sin bullermodell. Automatisk väljer det lättaste sättet för din processor. ONNX Runtime använder mer CPU; välj det bara om Automatisk ger dig problem. En förändring startar om mikrofonen för ett ögonblick.
set-engine-auto = Automatisk
set-engine-onnx = ONNX körtid
set-terminal = Använd HudhMic från en terminal
set-headless = Kör utan fönster
set-about = Om vad?
set-version = Version { $version } · Ljuddämpning i realtid för Linux
set-website = Webbplats
set-report = Rapportera ett problem
set-licenses = Licenser
set-credits = Ljudmodell: DPDFNet · Teckensnitt: Geist och Geist Mono (SIL Open Font License) · Ikoner: Lucide (ISC) · Översatt på Weblate
set-licenses-title = Licenser
set-licenses-close = Stäng
# About › Licenses: the section of the Rust libraries HushMic is built from.
set-licenses-crates = Rostlådor
# Under an MPL-2.0 crate’s license: where its source code is.
set-licenses-source = Källkod: { $url }

# First run.
# The steps' name for screen readers, e.g. "Step 2 of 3: Hear it work".
fr-steps-name = Steg { $n } { $total } : { $step }
fr-step-mic = Mikrofoner
fr-step-hear = Hör det fungera
fr-step-apps = Använd den i dina appar
fr-skip = Hoppa över
fr-back = Tillbaka
fr-files-only = Bara här för att rensa inspelningar?
fr-files-go = Gå till filer
fr-continue = Fortsätt
fr-done = Utfärdat
fr-mic-title = Vilken mikrofon ska HushMic rengöra?
fr-mic-sub = Du kan ändra det när som helst på Live.
fr-mic-default-note = Följer dina ljudinställningar. Nu: { $device }
fr-mic-usb = USB-mikrofon
fr-mic-builtin = Din dator är mikrofon
fr-mic-headset = Mikrofon för headset
fr-mic-bluetooth = Bluetooth-mikrofon
fr-mic-other = Mikrofoner
fr-level = Nivå
fr-level-cap = Tala: baren rör sig när mikrofonen hör dig.
fr-level-old = Nivån visar på nyare PipeWire-versioner.HushMic fungerar åt båda hållen.
fr-engine-ready = HushMic är redo i bakgrunden.
fr-engine-starting = HushMic börjar i bakgrunden…
fr-engine-off = Du kan sätta på den i nästa steg.
fr-hear-title = Prata, skriv sedan eller knacka på skrivbordet.
fr-hear-sub = Det här är vad dina appar hör.
fr-hear-bypass-sub = Sätt på mikrofonen för att höra den fungera.
# The adaptive engine paused noise suppression for a while
# (the computer is too busy); the title is live-title-unfiltered.
fr-hear-unfiltered-sub = Din dator är upptagen, så ljuddämpningen är pausad för tillfället.
fr-hear-muted-title = HushMic är dämpad.
fr-hear-muted-sub = Ta bort den för att höra den fungera.
fr-hear-off-sub = Sätt på den för att höra den fungera.
fr-hear-pic = Din röst går igenom till dina appar; bakgrundsljudet stannar kvar.
# Step 2: plays the last 10 seconds, cleaned, until Stop (mic-stop).
fr-hear-play = Spela de senaste 10 sekunderna
fr-hear-later-live = Senare, Live låter dig spela upp de senaste 10 sekunderna och höra din ursprungliga mikrofon på samma ord.
fr-apps-title = Använd HushMic i dina appar.
fr-apps-sub = I Zoom, Google Meet, Team eller någon samtal eller inspelning app, öppna sina ljudinställningar och plocka HushMic som mikrofon.
# A picture of Zoom's audio settings (not a control), with its caption.
fr-apps-example = Zooma · Ljud
fr-apps-example-cap = I Zoom ser det ut så här.
fr-apps-example-name = I Zoom ser det ut så här: Mikrofon, HushMic.
# The switch under the example is set-default-mic, as in Settings › Apps.
fr-apps-default-cap = Sätt på den här om du inte är säker. Zoom, Meet och Team sedan använda HushMic automatiskt.
fr-apps-waiting = Väntar på en app för att använda HushMic…
# $app is the app's own name, e.g. "Firefox".
fr-apps-using = { $app } använder HushMic.
fr-apps-using-anon = En app använder HushMic.

## Desktop notifications
## Bodies that relay a captured error message stay English (diagnostic
## content); only fixed titles and bodies are localized.

notify-mictest-title = Mikprovning
notify-mictest-failed-title = Misslyckades med Mic- test
notify-mictest-recording-body = Inspelning { $secs } sekunder - tala i din mikrofon…
notify-mictest-playing-raw-body = Spela den råa inspelningen (utan HushMic)…
notify-mictest-playing-clean-body = Spela den rengjorda inspelningen (vad dina appar hör)…
notify-mictest-finished-body = Mic test klar — den andra uppspelningen borde ha haft mycket mindre bakgrundsljud.
notify-mictest-cancelled-body = Stoppade — ljudinställningarna ändrades under testet.
notify-mictest-blocked-running = Ett mikrofontest är redan igång.
notify-mictest-blocked-disabled = Sätt på ljuddämpning först – testet jämför den råa mikrofonen med den rengjorda ljuddämparen.
notify-mictest-blocked-no-node = HushMics virtuella mikrofon är inte uppe ännu — försök igen på några sekunder.
notify-mictest-blocked-no-probe = Kunde inte fråga PipeWire efter mikrofonerna — kör PipeWire?
notify-no-feeder-body = Kunde inte hitta mikrofonen som matade HushMic.
notify-window-failed-body = HushMic kunde inte öppna sitt fönster på den här skärmen.
# "hushmic miccheck" is a command: keep it as-is.
notify-window-failed-miccheck = För att testa din mikrofon utan fönstret, kör: hyshmic miccheck

notify-no-tray-title = HushMic körs utan en ikon i brickan
notify-no-tray-body = Ingen systembricka hittades. Starta HushMic igen för att öppna sitt fönster, eller använd hyshmic status, läge och inställning i en terminal. På GNOME lägger tillägget App Indicator och KstatusNotifierItem Support till en bricka.

notify-chain-failed-summary = HushMic kunde inte starta den virtuella mikrofonen
notify-chain-stuck-summary = HushMic fortsätter att förlora den virtuella mikrofonen
notify-chain-stuck-body = Återskapa det fortsätter att misslyckas — kör PipeWire? Kör "hushmic --doktor" från en terminal för detaljer.
notify-chain-flapping-summary = HushMic hela tiden starta om den virtuella mikrofonen
notify-chain-flapping-body = Det gick ner och återskapades flera gånger under de senaste minuterna — ljudinställningen kan vara instabil. Kör "hushmic --doktor" från en terminal för detaljer.
notify-running-again-summary = HushMic är igång igen
notify-running-again-body = Den virtuella mikrofonen är tillbaka.
notify-speakers-failed-summary = HushMic kunde inte starta HushMic-högtalare
notify-speakers-failed-body = Kör "hyshmic - Doctor" för detaljer.
notify-speakers-running-again-summary = HushMic-högtalare kör igen
notify-speakers-running-again-body = Det du hör är städat igen.

# After Off or Quit while an app used HushMic.
notify-direct-off-summary = HushMic är avstängd.
notify-direct-quit-summary = HushMic har slutat
# $apps names them (one app's name, notify-apps-two or notify-apps-many),
# $count is how many, $mic is the microphone they hear now, e.g.
# "Zoom now hears RODE NT-USB directly, without noise suppression."
notify-direct-body = { $count ->
        [one] { $apps } hör nu { $mic } direkt, utan bullerdämpning.
       *[other] { $apps } hör nu { $mic } direkt, utan bullerdämpning.
    }
# The button on "HushMic is off": noise suppression on again.
notify-turn-on = Sätt på
# The buttons on "No sound from …": $mic is the one other microphone.
notify-use-mic = Använd { $mic }
notify-open-hushmic = Öppna HushMic
notify-apps-two = { $app1 } och { $app2 }
# $count is 3 or more.
notify-apps-many = { $count }-appar
notify-your-mic = din mikrofon
notify-mic-stuck-summary = HushMic mikrofonen är inte ansluten
notify-mic-stuck-body = PipeWire ansluter inte den här mikrofonen till HushMic, inte ens efter tre omstarter. Koppla ur den och koppla in den igen, eller välj en annan mikrofon i HushMics fönster.
notify-reroute-summary = En annan app är omdirigering av HushMic mikrofon
notify-reroute-body = Ett löpande ljudverktyg (EasyEffects?) fortsätter att omdirigera HushMic's ingång till sig själv. I EasyEffects, inaktivera "Process All Input Streams" (eller exkludera hyshmic_input), starta sedan om HushMic.

# The user (or another app) switched the system default microphone away
# from HushMic while "Use HushMic as the default microphone" was on; $device is
# the new default's name. Settings › Apps then offers "Make it the default
# again".
notify-default-released-summary = HushMic är inte längre standardmikrofon
notify-default-released-open = Appar använder nu { $device } direkt. För att göra HushMic till standard igen, öppna dess Inställningar › Appar.

# $mic is the chosen microphone, $standin the one HushMic uses meanwhile
# (or notify-system-default).
notify-mic-fallback-body = { $mic } kopplades bort. HushMic använder { $standin } för tillfället.
notify-mic-return-body = { $mic } är tillbaka. HushMic bytte tillbaka till den från { $standin } .
# "System default" moved to another microphone while an app uses HushMic.
notify-default-switched-body = HushMic rengör nu { $new }, den nya standardmikrofonen (det var { $old }).
notify-system-default = systemets standardvärde

notify-shortcuts-title = HushMic genvägar
notify-shortcuts-body = Det här skrivbordet kan inte öppna genvägseditorn härifrån. Leta efter HushMic i systemets snabbtangentinställningar för att ändra tangenterna.

# The first time the user closes the window (sent once): closing does not
# stop HushMic.
notify-closed-summary = HushMic är fortfarande igång
notify-closed-body = Öppna den igen från brickan eller din app-meny.
# A setting changed in the window took effect, but writing it to the
# config file failed (it is lost at the next start). The body is the
# technical reason ("could not write <path>: <why>").
notify-settings-unsaved-summary = FuskMic kunde inte spara dina inställningar
# Files cleaned while the window was closed or in the background, not
# saved yet: with Save all (Save for one) and Show.
notify-files-ready = { $count ->
        [one] 1 inspelning är klar.
       *[other] { $count } inspelningar är klara.
    }
notify-files-ready-body = { $count ->
        [one] Den är inte sparad ännu.
       *[other] De är inte sparade ännu.
    }
notify-files-save = Spara
notify-files-save-all = Spara alla
# Every one of them was saved (Save all, or a Save asked while it cleaned).
notify-files-saved = { $count ->
        [one] 1 inspelning sparad.
       *[other] { $count } inspelningar sparade.
    }
# Save all from the note: some couldn't be saved (the window says why).
notify-files-not-saved = { $count ->
        [one] 1 inspelning kunde inte sparas.
       *[other] { $count } inspelningar kunde inte sparas.
    }
notify-files-show = Visa
# When every one of them was saved: where.
notify-files-saved-next = { $count ->
        [one] Sparad bredvid originalet.
       *[other] Sparade bredvid originalen.
    }
# $folder is a folder's short name, e.g. "Recordings/Cleaned".
notify-files-saved-in = Sparad i { $folder } .
notify-files-show-in-folder = Visa i korg
# The file chooser's filter for audio and video files.
files-chooser-recordings = Inspelningar
# The file chooser's other filter: every file, whatever its type.
files-chooser-all = Alla filer
# The folder chooser's title, asked once in the Flatpak (Save can't write next to the originals there).
files-choose-folder = Välj vart rengjorda filer går

notify-autostart-denied-title = Autostart tilläts inte
notify-autostart-denied-body = Skrivbordet nekade HushMic autostart begäran. Du kan tillåta det i dina systeminställningar under programbehörigheter / bakgrundsappar.

## The last 10 seconds: the result of a replayed take and the level.

miccheck-quieter-much = Mycket tystare
miccheck-quieter-clearly = Helt klart tystare
miccheck-quieter-slightly = Något tystare
miccheck-quieter-same = Ungefär samma
# A measured difference in decibels, after the word; $db is a whole number.
miccheck-db = ({ $db } dB)
miccheck-level-waiting = Säg några ord.
miccheck-level-good = Låter bra.
miccheck-level-quiet = Mycket tyst
miccheck-level-loud = För högt
miccheck-level-silent = Inget ljud
