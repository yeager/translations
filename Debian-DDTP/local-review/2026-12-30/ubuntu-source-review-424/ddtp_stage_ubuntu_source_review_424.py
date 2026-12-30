#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 424."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'battery-stats': ('Samlar statistik om bärbara datorers batteriladdning',
                   ['Det här paketet tillhandahåller battery-stats-collector, en bakgrundsprocess som '
                    'regelbundet samlar in statistik om laddningen hos de batterier som finns.',
                    'Det tillhandahåller också ett binärprogram som heter battery-graph och kan generera '
                    'qplot-diagram över batteriernas laddnings- och urladdningsmönster över tid.',
                    'Observera att APM eller ACPI måste vara aktiverat och fungera i kärnan.']),
 'libclass-dbi-mysql-perl': ('Utökningar av Class::DBI för MySQL',
                             ['Modulen Class::DBI::mysql är en utökning av Class::DBI som innehåller flera '
                              'funktioner och optimeringar för MySQL-databasen.']),
 'libclass-dbi-perl': ('Praktiskt abstraktionslager för en databas',
                       ['Class::DBI tillhandahåller ett enkelt lager för mappning mellan databas och objekt '
                        'och kan också användas för att implementera flera databasfunktioner på högre nivå, '
                        'exempelvis utlösare, referensintegritet och kaskadradering, på programnivå i '
                        'stället för på databasnivå.',
                        'Det är särskilt användbart när databasen saknar stöd för dessa funktioner, som i '
                        'MySQL, eller när koden ska vara portabel mellan flera databaser som kan '
                        'implementera funktionerna på olika sätt.',
                        'Class::DBI syftar kort sagt till att göra det enkelt att tillämpa bästa praxis på '
                        'data som lagras i en relationsdatabas.']),
 'libhtscodecs2': ('Särskilda komprimeringsmetoder för CRAM med flera',
                   ['Det här biblioteket implementerar de särskilda CRAM-kodekar som används för '
                    'blocktyperna ”EXTERNAL”. De består av två varianter av rANS-kodeken med 8- respektive '
                    '16-bitars renormalisering, där den senare även stöder längdkodning och bitpackning, en '
                    'dynamisk aritmetisk kodare samt särskilda kodekar för komprimering av namn och ID:n och '
                    'för komprimering av kvalitetspoäng, härledda från fqzcomp.',
                    'De levereras med små testverktyg för kommandoraden som både kan användas för att '
                    'undersöka komprimering och ingår i testramverket.']),
 'liblocal-lib-perl': ('Modul för att använda en lokal sökväg för Perl-moduler',
                       ['local::lib är en Perl-modul som ger ett snabbt och bekvämt sätt att skapa ett '
                        'användarlokalt bibliotek i användarens hemkatalog. Den skapar och skriver också ut '
                        'en lista över miljövariabler med syntax som passar användarens aktuella skal enligt '
                        'miljövariabeln SHELL. Listan kan läggas direkt i skalets konfigurationsfil.',
                        'Mer allmänt gör modulen det möjligt att initiera och använda en katalog med '
                        'Perl-moduler utanför Perls @INC. Det gör det enklare att leverera ett program med '
                        'en programspecifik kopia av en Perl-modul eller en samling moduler. Det är också '
                        'användbart när en uppströmsunderhållare ännu inte har tillämpat en korrigering som '
                        'behövs för programmet.']),
 'libsuitesparse-dev': ('Bibliotek för beräkningar med glesa matriser (utvecklingsfiler)',
                        ['SuiteSparse är en samling bibliotek för beräkningar med glesa matriser. Det här '
                         'paketet innehåller följande bibliotek:',
                         'AMD ungefärlig minsta grad-ordning',
                         'CAMD symmetrisk ungefärlig minsta grad-ordning',
                         'BTF permutation till blocktriangulär form (beta)',
                         'COLAMD ungefärlig minsta grad-ordning för kolumner',
                         'CCOLAMD begränsad ungefärlig minsta grad-ordning för kolumner',
                         'CHOLMOD gles Cholesky-faktorisering',
                         'CXSparse ett kompakt paket för glesa matriser',
                         'KLU gles LU-faktorisering, främst för kretssimulering',
                         'LDL en enkel LDL’-faktorisering',
                         'UMFPACK gles LU-faktorisering',
                         'ParU osymmetrisk flerfrontsbaserad, flertrådad gles LU-faktorisering',
                         'RBio läser och skriver glesa matriser i Rutherford/Boeing-format',
                         'SPQR gles QR-faktorisering',
                         'Mongoose ett bibliotek för grafpartitionering som snabbt kan beräkna kantsnitt',
                         'SPEX löser glesa linjära system med exakt aritmetik',
                         'SuiteSparse_config konfigurationsrutiner för alla ovanstående paket.',
                         'Det här paketet innehåller statiska bibliotek och headerfiler.']),
 'pcs': ('Konfigurationssystem för Pacemaker',
         ['pcs är ett verktyg för att konfigurera corosync och pacemaker. Det gör det enkelt att visa, ändra '
          'och skapa kluster baserade på pacemaker.',
          'pcs tillhandahåller även pcsd, som fungerar som ett grafiskt gränssnitt (GUI) och en fjärrserver för '
          'pcs. Tillsammans utgör pcs och pcsd det rekommenderade konfigurationsverktyget för pacemaker.']),
 'rev-plugins': ('Efterklangsinsticksmodul för LADSPA',
                 ['Insticksmodulen har två ingångar för stereodrift och kod som förhindrar denormalisering '
                  'av flyttal. Den bygger på gverb av Juhana Sadeharju, men koden är helt egen.']),
 'swh-lv2': ('Steve Harris SWH-insticksmoduler porterade till LV2',
             ['Det här paketet tillhandahåller Steve Harris SWH-insticksmoduler i en version för '
              'LV2-specifikationen.',
              'Det finns ett stort antal effekter, exempelvis filter, harmoniska generatorer och '
              'tonhöjdsförskjutare, för LV2-kompatibla värdprogram (Qtractor, Ardour, lv2rack). Här är en '
              'lista över de effekter som tillhandahålls:',
              'inv, flanger, diode, comb, notch_iir, sc2, debug, amp, zm1, matrix_spatialiser, bandpass_iir, '
              'lookahead_limiter_const, fast_lookahead_limiter, am_pitchshift, revdelay, valve_rect, '
              'delayorama, harmonic_gen, sifter, decimator, foverdrive, matrix_st_ms, step_muxer, '
              'tape_delay, pointer_cast, xfade, dj_flanger, single_para, dc_remove, satan_maximiser, '
              'phasers, foldover, matrix_ms_st, freq_tracker, bode_shifter, alias, dyson_compress, dj_eq, '
              'comb_splitter, hermes_filter, valve, bode_shifter_cv, multivoice_chorus, plate, latency, '
              'fad_delay, split, allpass, const, hilbert, fm_osc, sin_cos, crossover_dist, triple_para, '
              'hard_limiter, imp, chebstortion, vynil, svf, rate_shifter, surround_encoder, se4, sc1, '
              'lookahead_limiter, divider, impulse, lowpass_iir, karaoke, sc4, shaper, butterworth, '
              'gong_beater, gsm, sinus_wavewrapper, declip, gverb, transient, pitch_scale, ls_filter, '
              'ringmod, sc3, gate, delay, giant_flange, lcr_delay, mod_delay, smooth_decimate, wave_terrain, '
              'highpass_iir, analogue_osc, retro_flange, mbeq, simple_comb, gong, decay, bandpass_a_iir'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-424.json').read_text()):
   name=raw['package']
   if name not in REVIEW or name in existing:continue
   short,paras=REVIEW[name]
   row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   if not row:
    print(name,'held by draft checks',flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Compared Ubuntu suggestion with Debian source and corrected wording and technical terms.',
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
