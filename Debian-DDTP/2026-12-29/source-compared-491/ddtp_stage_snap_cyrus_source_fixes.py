#!/usr/bin/env python3
"""Stage source-compared Snapcast and Cyrus descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'snapclient': (
        'Snapcast-klient',
        ['Snapcast är en klient-serverbaserad ljudspelare för flera rum där alla klienter är tidssynkroniserade med servern för att spela upp exakt synkroniserat ljud. Den är ingen fristående spelare utan ett tillägg som gör din befintliga ljudspelare till en Sonos-liknande lösning för flera rum.',
         'Paketet innehåller klienten som ansluter till servern och spelar upp ljudet.'],
        'Klienter, server, synkronisering och tilläggets funktion har jämförts med källan.'),
    'cyrus-admin': (
        'Cyrus e-postsystem – administrationsverktyg',
        ['Paketet tillhandahåller administrationsverktygen för Cyrus IMAPd-sviten. Det innehåller verktyget cyradm för att administrera både lokala och fjärrbaserade Cyrus-e-postsystem. Det innehåller också sieveshell och dess föråldrade motsvarighet installsieve, som kan användas för att hantera sieve-skript.',
         'Mer information finns i paketet cyrus-common.'],
        'Verktygsnamnen cyradm, sieveshell och installsieve samt cyrus-common har bevarats.'),
}

if __name__ == '__main__':
    staging.main()
