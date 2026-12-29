#!/usr/bin/env python3
"""Stage source-compared graphics and virtualisation descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'libglew-dev': (
        'OpenGL Extension Wrangler – utvecklingsmiljö för X11',
        ['OpenGL Extension Wrangler, förkortat GLEW, är ett bibliotek som initierar OpenGL-tillägg på ett enkelt och portabelt sätt. När programmet har initierat biblioteket och kontrollerat vilka tillägg som är tillgängliga kan det anropa tilläggens ingångspunkter. GLEW stöder för närvarande nästan alla tillägg i OpenGL:s tilläggsregister (http://www.opengl.org/registry).',
         'Paketet innehåller utvecklingsdokumentationen och de headerfiler som behövs.'],
        'GLEW, OpenGL, ingångspunkter och headerfiler har kontrollerats mot källan.'),
    'xen-utils-4.20': (
        'Administrationsverktyg för Xen',
        ['Verktygen för användarrymden används för att hantera ett system som virtualiseras med Xens virtuella maskinmonitor.',
         'qemu-utils och seabios behövs för ”Xen HVM” (amd64).'],
        'Paketnamnen qemu-utils och seabios samt Xen HVM har bevarats.'),
    'freerdp3-wayland': (
        'RDP-klient för Windows Terminal Services – övergångspaket för Wayland-klient',
        ['FreeRDP är en fri klient- och serverimplementation av Remote Desktop Protocol (RDP).',
         'Paketet tillhandahåller kompatibilitetslänkar för övergången från freerdp3-wayland (binärfilen wlfreerdp3) till freerdp-wayland (binärfilen wlfreerdp).'],
        'Övergångens riktning, paketnamn och binärfilernas namn har jämförts med källan.'),
    'gamescope': (
        'Mikrokompositör för spelskalning',
        ['Gamescope omsluter spelen och ger dem alternativ för skalning och helskärmsläge. Det tillhandahåller en Wayland-kompositör för spelen och kan självt köras under både Wayland och X.org.',
         'Spelet ser en virtuell skärm med den upplösning du angav. Du ser en skalad bild i ett fönster eller i helskärm. Det är användbart när spelet eller systemet inte tillåter att spelet körs med skärmens eller fönstrets ursprungliga storlek. Du kan också använda heltalsskalning för att behålla skarpa, pixelerade bildpunkter.'],
        'Gamescope, Wayland, X.org och heltalsskalning har kontrollerats mot källan.'),
}

if __name__ == '__main__':
    staging.main()
