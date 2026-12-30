#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 429."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'r-cran-brglm2': ('Biasreduktion i generaliserade linjära modeller',
                   ['Skattning och inferens från generaliserade linjära modeller med olika metoder för '
                    'biasreduktion och maximering av en penaliserad likelihood där potenser av Jeffreys '
                    'priorfördelning används som straffterm. Anpassningsmetoden ”brglmFit()” kan minska '
                    'skattningarnas bias genom att lösa antingen de justerade score-ekvationerna för '
                    'reduktion av medelvärdets bias enligt Firth (1993) <doi:10.1093/biomet/80.1.27> och '
                    'Kosmidis och Firth (2009) <doi:10.1093/biomet/asp055>, eller motsvarande ekvationer för '
                    'medianens bias enligt Kenne et al. (2017) <doi:10.1093/biomet/asx046>. Den kan också '
                    'direkt subtrahera en skattning av bias hos maximum likelihood-skattaren från maximum '
                    'likelihood-skattningarna enligt Cordeiro och McCullagh (1991) '
                    '<https://www.jstor.org/stable/2345592>. Se Kosmidis et al. (2020) '
                    '<doi:10.1007/s11222-019-09860-6> för mer information. I samtliga fall sker skattningen '
                    'med en kvasi-Fisher-algoritm, och det finns S3-metoder för att konstruera '
                    'konfidensintervall för skattningarna med reducerad bias. För generaliserade linjära '
                    'modeller med binomiala och multinomiala responser, både ordinala och nominala, har '
                    'metoderna med justerade score-ekvationer för reduktion av medelvärdets och medianens '
                    'bias visat sig ge skattningar med bättre frekventistiska egenskaper. Skattningarna är '
                    'också alltid ändliga, även när maximum likelihood-skattningarna är oändliga, exempelvis '
                    'vid fullständig och kvasi-fullständig separation. Se Kosmidis och Firth (2020) '
                    '<doi:10.1093/biomet/asaa052> för ett bevis för reduktion av medelvärdets bias i '
                    'logistisk regression. Anpassningsmetoden ”mdyplFit()” anpassar logistiska '
                    'regressionsmodeller genom att maximera likelihood med Diaconis–Ylvisakers '
                    'priorfördelning som straffterm, vilket också garanterar ändliga skattningar. '
                    'Korrigeringar för hög dimensionalitet under proportionell asymptotik kan tillämpas på '
                    'de resulterande objekten. Se Sterzinger och Kosmidis (2024) '
                    '<doi:10.48550/arXiv.2311.07419> för mer information.']),
 'r-cran-cftime': ('Använd CF-kompatibla kalendrar med klimatprojektionsdata',
                   ['Stöd för alla kalendrar som anges i Climate and Forecast (CF) Metadata Conventions för '
                    'klimat- och prognosdata. CF-konventionerna används ofta för att distribuera filer med '
                    'klimatobservationer eller projektioner, däribland data från Coupled Model '
                    'Intercomparison Project (CMIP) som används av klimatforskare och FN:s klimatpanel '
                    '(IPCC). Det här paketet gör det möjligt att arbeta med alla CF-kompatibla kalendrar, '
                    'varav många inte är kompatibla med POSIXt. CF:s tidskoordinat definieras formellt i '
                    'dokumentet med CF-metadatakonventionerna på https://cfconventions.org/ '
                    'Data/cf-conventions/cf-conventions-1.12/cf-conventions.html#time-coordinate.']),
 'r-cran-gmm': ('GNU R: generaliserad momentmetod och generaliserad empirisk likelihood',
                ['Det här GNU R-paketet innehåller en komplett uppsättning verktyg för att skatta modeller '
                 'som bygger på momentvillkor. Det omfattar den generaliserade momentmetoden i två steg '
                 '(Hansen 1982; <doi:10.2307/1912775>), itererad GMM och skattaren med kontinuerlig '
                 'uppdatering (Hansen, Eaton och Yaron 1996; <doi:10.2307/1392442>) samt flera metoder som '
                 'tillhör familjen skattare baserade på generaliserad empirisk likelihood (Smith 1997; '
                 '<doi:10.1111/j.0013-0133.1997.174.x>, Kitamura 1997; <doi:10.1214/aos/1069362388>, Newey '
                 'och Smith 2004; <doi:10.1111/j.1468-0262.2004.00482.x> och Anatolyev 2005 '
                 '<doi:10.1111/j.1468-0262.2005.00601.x>).']),
 'r-cran-spacefillr': ('Slumpmässiga och kvasislumpmässiga rumsfyllande följder',
                       ['Genererar slumpmässiga och kvasislumpmässiga rumsfyllande följder. Följande följder '
                        'stöds: Halton, Sobol, Sobol med Owen-omblandning, Sobol med Owen-omblandning och '
                        'fel fördelade som blått brus, progressivt jitterade följder, progressivt '
                        'flerdubbelt jitterade följder (PMJ), PMJ med blått brus, PMJ02 och PMJ02 med blått '
                        'brus. Ett C++-API ingår. Metoderna bygger på ”Constructing Sobol sequences with '
                        'better two-dimensional projections” (2012) <doi:10.1137/070709359> av S. Joe och F. '
                        'Y. Kuo, ”Progressive Multi-Jittered Sample Sequences” (2018) <https://graphics.- '
                        'pixar.com/library/ProgressiveMultiJitteredSampling/paper.pdf> av P. Christensen, A. '
                        'Kensler och C. Kilpatrick samt ”A Low-Discrepancy Sampler that Distributes Monte '
                        'Carlo Errors as a Blue Noise in Screen Space” (2019) av E. Heitz, B. Laurent, O. '
                        'Victor, C. David och I. Jean-Claude, <doi:10.1145/3306307.3328191>.'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-429.json').read_text()):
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
