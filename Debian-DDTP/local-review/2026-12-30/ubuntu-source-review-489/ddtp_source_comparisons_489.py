"""Contextual comparison against the cached Debian description."""
from ddtp_source_comparisons_446 import wrap, bullets
import textwrap
P='\n .\n'
def nested(items):
 return '\n'.join(textwrap.fill(head,79,initial_indent='  * ',subsequent_indent='    ')+'\n'+'\n'.join(textwrap.fill(line,79,initial_indent='    - ',subsequent_indent='      ',break_on_hyphens=False) for line in lines) for head,lines in items)
REVIEW={
 'victoria-metrics':('Snabb, kostnadseffektiv och skalbar tidsseriedatabas',
 wrap('VictoriaMetrics är en snabb, kostnadseffektiv och skalbar tidsseriedatabas. Den kan användas som fjärrlagring under lång tid för Prometheus.')+P+
 wrap('Framträdande funktioner:')+'\n'+bullets([
 'Stöder Prometheus fråge-API, så att den kan ersätta Prometheus direkt i Grafana. VictoriaMetrics implementerar frågespråket MetricsQL som är inspirerat av PromQL.',
 'Stöder en global frågevy. Flera Prometheus-instanser kan skriva data till VictoriaMetrics. Dessa data kan sedan användas i en enda fråga.',
 'Hög prestanda och god skalbarhet för både infogningar och urval. Den överträffar InfluxDB och TimescaleDB med upp till 20 gånger.',
 'Använder 10 gånger mindre RAM än InfluxDB vid arbete med miljontals unika tidsserier (så kallad hög kardinalitet).',
 'Optimerad för tidsserier med hög omsättning, till exempel mätvärden från prometheus-operator vid täta driftsättningar i Kubernetes.',
 'Hög datakomprimering gör att upp till 70 gånger fler datapunkter kan lagras på begränsat utrymme jämfört med TimescaleDB.',
 'Optimerad för lagring med hög I/O-latens och få IOPS, exempelvis hårddiskar (HDD) och nätverkslagring i AWS, Google Cloud och Microsoft Azure.',
 'En VictoriaMetrics-nod kan ersätta måttligt stora kluster byggda med konkurrerande lösningar som Thanos, M3DB, Cortex, InfluxDB eller TimescaleDB.'
 ],'*')+'\n'+
 nested([('Enkel drift:',[
 'VictoriaMetrics består av en enda liten körbar fil utan externa beroenden.',
 'All konfiguration görs via uttryckliga kommandoradsflaggor med rimliga standardvärden.',
 'Alla data lagras i en enda katalog som anges med flaggan -storageDataPath.',
 'Snabba och enkla säkerhetskopior från ögonblicksbilder till S3 eller GCS med vmbackup / vmrestore.',
 'Datamigrering mellan VictoriaMetrics, Prometheus och InfluxDB med vmctl.'
 ])])+'\n'+bullets(['Lagringen skyddas mot korruption vid oren avstängning, exempelvis OOM, maskinvaruåterställning eller kill -9, tack vare lagringsarkitekturen.'],'*')+'\n'+
 nested([('Stöder insamling, inmatning och återfyllning av mätvärden (#backfilling) via följande protokoll:',[
 'Mätvärden från Prometheus-exportörer som node_exporter.',
 'Prometheus remote write API',
 'InfluxDB line protocol',
 'Graphite-protokollet i klartext med taggar om -graphiteListenAddr är inställd.',
 'OpenTSDB put-meddelande om -opentsdbListenAddr är inställd.',
 'HTTP OpenTSDB /api/put-förfrågningar om -opentsdbHTTPListenAddr är inställd.',
 '/api/v1/import.'
 ])])+'\n'+bullets([
 'Fungerar väl med stora mängder tidsseriedata från Kubernetes, IoT-sensorer, uppkopplade bilar, industriell telemetri, finansdata och olika företagsarbetslaster.',
 'Har en klusterversion med öppen källkod.'
 ],'*'))
}
