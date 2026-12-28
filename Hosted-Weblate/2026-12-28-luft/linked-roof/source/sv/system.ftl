## Notices

messages-system-source = System

## Health

health-gpu-reset-title = Grafikdrivrutinen slutade svara
health-gpu-reset-body =
    { $day ->
        [today] Datorn startade om sig själv i dag kl. { $time }. I Inställningar ser du vad som kan förhindra att det händer igen.
       *[other] Datorn startade om sig själv den { $date } kl. { $time }. I Inställningar ser du vad som kan förhindra att det händer igen.
    }
health-gpu-reset-details = Detaljer

## Memory

memory-low-title = Luft har ont om minne
memory-low-app-body = { $app } använder { $size }. Tvinga den att avslutas så att resten fortsätter svara.
memory-low-container-body = En container använder { $size }. Tvinga den att avslutas så att resten fortsätter svara.
memory-low-force-quit = Tvinga avslut
oom-app-closed-title = { $app } stängdes för att frigöra minne
oom-container-closed-title = En container stängdes för att frigöra minne
oom-closed-body = Datorn höll på att få slut på minne, så den stängdes för att resten skulle fortsätta svara.
oom-closed-body-with-size = Datorn höll på att få slut på minne, så den stängdes för att resten skulle fortsätta svara. Den använde { $size }.

## Updates

updates-available-title = Systemuppdateringar är tillgängliga
updates-available-body = Öppna Inställningar för att hämta och installera dem.
updates-ready-title = Uppdateringarna är redo att installeras
updates-ready-body = Starta om när det passar dig för att installera dem.
