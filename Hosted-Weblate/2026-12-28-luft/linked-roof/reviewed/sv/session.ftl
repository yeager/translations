## Sign out, power off and restart dialog

end-session-log-out-user = { $userName } loggas ut?
end-session-log-out-title = Logga ut?
end-session-log-out-user-countdown =
    { $seconds ->
        [one] Om { $seconds } sekund stängs öppna appar och { $userName } återgår till inloggningsskärmen.
       *[other] Om { $seconds } sekunder stängs öppna appar och { $userName } återgår till inloggningsskärmen.
    }
end-session-log-out-countdown =
    { $seconds ->
        [one] Om { $seconds } sekund stängs öppna appar och du återgår till inloggningsskärmen.
       *[other] Om { $seconds } sekunder stängs öppna appar och du återgår till inloggningsskärmen.
    }
end-session-log-out-button = Logga ut
end-session-power-off-title = Vill du stänga av datorn?
end-session-power-off-updates-title = Installera uppdateringen och stänga av datorn?
end-session-power-off-countdown =
    { $seconds ->
        [one] Om { $seconds } sekund stängs öppna appar och datorn stängs av.
       *[other] Om { $seconds } sekunder stängs öppna appar och datorn stängs av.
    }
end-session-power-off-button = Stäng av
end-session-restart-title = Vill du starta om datorn?
end-session-restart-updates-title = Installera uppdateringen och starta om?
end-session-restart-countdown =
    { $seconds ->
        [one] Om { $seconds } sekund stängs öppna appar och datorn startas om.
       *[other] Om { $seconds } sekunder stängs öppna appar och datorn startas om.
    }
end-session-restart-button = Starta om
end-session-update-restart-title = Starta om och installera uppdateringen?
end-session-update-restart-countdown =
    { $seconds ->
        [one] Om { $seconds } sekund stängs öppna appar och datorn startas om för att installera uppdateringen.
       *[other] Om { $seconds } sekunder stängs öppna appar och datorn startas om för att installera uppdateringen.
    }
end-session-update-restart-button = Starta om och installera
end-session-install-updates = Installera uppdateringen som är klar
end-session-install-version = Installera version { $version }
end-session-version-nightly = { $release } nattligt bygge { $number }
end-session-low-battery = Låg batterinivå. Anslut laddaren innan du installerar uppdateringar.
end-session-busy-apps = Vissa appar är upptagna eller har osparat arbete
end-session-other-users = Andra användare är inloggade
end-session-cancel = Avbryt
end-session-boot-options = Starta om till startalternativen
end-session-remote-user = { $userName } (fjärr)
end-session-console-user = { $userName } (konsol)

end-session-awake-reason = Räknar ned till avstängning, omstart eller utloggning
end-session-power-options-title = Vad ska datorn göra?
end-session-power-options-description = Du tryckte på strömknappen.
end-session-suspend-button = Vila
end-session-installing = Installerar uppdateringen. Öppna appar stängs därefter.
end-session-install-failed = Det gick inte att installera uppdateringen.
