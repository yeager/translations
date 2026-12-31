#!/usr/bin/env python3
"""Compare selected Ubuntu drafts against the signed English descriptions."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
root=Path(__file__).parent
T={
'python3-specreduce':('Verktyg för datareduktion inom spektroskopi','Paketet specreduce tillhandahåller verktyg för datareduktion inom optisk och infraröd spektroskopi. Med dem kan man bygga exempelvis processkedjor för specifika instrument.\n\nFunktionerna är begränsade till grundläggande spektroskopisk reduktion. Grundläggande bildbearbetning, såsom subtraktion av bias, hanteras av ccdproc och andra paket, dataanalys av specutils och visualisering av specviz eller cubeviz.'),
'python3-sphinxcontrib-log-cabinet':('Organisera ändringsloggar i Sphinx','Organisera ändringsloggar som skapas av direktiven ``versionadded``, ``versionchanged`` och ``deprecated``. Loggen sorteras från nyaste till äldsta version. I HTML-dokumentation fälls äldre versioner ihop som standard.'),
'python3-sphinxcontrib.nwdiag':('Sphinx-tillägget nwdiag för Python 3','Paketet innehåller Sphinx-tillägget nwdiag. Med tillägget kan du infoga nätverksdiagram i Sphinx-dokument. Det renderar blockdiagram med hjälp av python3-nwdiag.'),
'python3-sphinxcontrib.serializinghtml':('Sphinx-byggare för serialiserad HTML','Modulen innehåller två Sphinx-byggare, json och pickle, som producerar serialiserad HTML-kod. Den tillhandahåller också en abstrakt klass för serialisering i egna format.\n\nSe avsnittet ”Serialization builder details” i Sphinx-dokumentationen för information om utdatas utseende och konfiguration.'),
'python3-tiktoken':('Snabb tokeniserare för byteparskodning','En snabb tokeniserare för byteparskodning avsedd för OpenAI:s modeller.'),
'python3-torchaudio':('Bibliotek för ljudbearbetning med PyTorch','Torchaudio syftar till att tillämpa PyTorch på ljudområdet. Genom stödet för PyTorch följer torchaudio samma filosofi med kraftfull GPU-acceleration, fokus på träningsbara funktioner via autograd-systemet och enhetlig stil för tensor- och dimensionsnamn. Det är därför främst ett bibliotek för maskininlärning.\n\nFördelarna med PyTorch märks i torchaudio genom att alla beräkningar utförs med PyTorch-operationer. Det gör biblioteket lättanvänt och till ett naturligt tillägg.'),
'python3-traitsui':('Verktygsoberoende gränssnittslager för Traits','Traitsui-projektet innehåller ett verktygsoberoende abstraktionslager för grafiska gränssnitt som stöder Traits-paketets visualiseringsfunktioner. Du kan skriva kod mot Traits API (vyer, objekt, redigerare med mera) och låta traitsui, det valda verktygspaketet och dess bakände sköta visningen.'),
'python3-upsetplot':('UpSet-diagram med Pandas och Matplotlib','Detta är en annan Python-implementation av UpSet-diagram av Lex med flera [Lex2014]_. Diagrammen visualiserar överlappningar mellan mängder och är mer lättlästa än Venndiagram. Dokumentation finns på https://upsetplot.readthedocs.io.\n\nBiblioteket ``upsetplot`` strävar efter att ge ett enkelt gränssnitt med en utbyggbar, objektorienterad design.'),
'python3-zope.testing':('Testverktyg för Zope i Python 3','Paketet innehåller flera testramverk. Det har en flexibel testkörare och stöder både doctest och unittest.\n\nDetta är Python 3-versionen.'),
'fonts-atarist':('Monokromt systemteckensnitt från Atari ST','Detta är en omarbetad version av det högupplösta systemteckensnitt som ursprungligen fanns på hemdatorn Atari ST. Det är ett teckenbreddsfast bitmappsteckensnitt som finns i en enda storlek på 8x16 pixlar.'),
'fonts-bajaderka':('Teckensnitt inspirerat av skyltmålare i Warszawa','Teckensnittet är inspirerat av bokstäverna på små skyltar i Warszawas butiker. Bokstäverna har detaljer som är typiska för traditionell kalligrafi, med synliga penseldrag som påminner om Warszawas skyltmålares charmfulla stil.'),
'fonts-campania':('Teckensnitt för analys med romerska siffror','Campania är ett OpenType-teckensnitt för analys med romerska siffror inom musikteorin. Det finns även i TrueType- och WOFF-versioner. Det lägger till kontextuella ersättningar och positioneringsregler för tecknen från Doulos (SIL), så att du kan skriva de vanligaste symbolerna på vanligt sätt.\n\nTeckensnittet bör fungera i alla program med rimligt stöd för OpenType. Det har testats i MuseScore och LibreOffice.'),
'fonts-ddc-uchen':('Fritt tibetanskt OpenType-teckensnitt','Detta är ett fritt tibetanskt OpenType-teckensnitt som Christopher John Fynn har skapat för Dzongkha Development Commission.'),
'fonts-evertype-conakry':('Graphite-teckensnitt för N’Ko','Conakry är ett avancerat teckensnitt som använder en Graphite-beskrivning för N’Ko-skriften, som används av mandespråkiga samhällen i Västafrika.'),
'fonts-karmilla':('Utökad grotesk i latinsk stil','Karmilla är en grotesk teckensnittsfamilj som stöder språk med latinsk och kyrillisk skrift. Den finns i rak stil och i två vikter, Regular och Bold.\n\nKarmilla är en avknoppning av Karla av Jonathan Pinhorn.'),
'fonts-kode-mono':('Teckenbreddsfast teckensnitt','Teckensnittet är utformat för att förbättra användarupplevelsen och återspegla våra principer om funktionalitet och tidlöshet.'),
'fonts-kouzan-mouhitsu':('Japanskt penselteckensnitt Kouzan-Mouhitsu','Kouzan-Mouhitsu är ett japanskt teckensnitt i penselstil skapat av Kouzan Aoyagi. Det innehåller omkring 13 000 glyfer.\n\nDet lämpar sig för att trycka haiku, nyårskort och liknande.'),
'fonts-national-park':('Teckensnitt som efterliknar National Parks skyltar','Ett teckensnitt som efterliknar National Park Services skyltar, vilka fräses ut med ett frässtål. Det finns i fyra vikter.'),
'fonts-rocknroll':('Teckensnitt i popstil','RocknRoll är ett originellt teckensnitt i popstil. Streck med varierande intensitet ger fart och de rundade punkterna skapar ett livligt och dynamiskt intryck.\n\nSe https://fontworks.co.jp/fontsearch/rocknrollstd-db/'),
}
out=[]
for r in json.loads((root/'DDTP-ubuntu-review-selection-039.json').read_text()):
 if r['package'] not in T:continue
 short,long=T[r['package']]
 if r['package']=='python3-torchaudio':long=long.replace('\n\n',' ')
 long='\n .\n'.join('\n'.join(textwrap.fill(line,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for line in p.splitlines()) for p in long.split('\n\n'))
 out.append(dict(r,candidate_short=short,candidate_long=long,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(short,long),language_checked=True,second_pass_checked=True,review_stage='local_assistant_source_comparison',review_note='Compared source meaning, names and paragraph structure.'))
(root/'DDTP-ubuntu-proposals-039.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Locally revised',len(out))
