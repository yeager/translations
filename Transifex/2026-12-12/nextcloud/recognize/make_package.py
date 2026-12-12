import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent
rows=json.loads((D/'recognize-source.json').read_text())
long='''Smart märkning av medier och ansiktsigenkänning med maskininlärningsmodeller som körs lokalt.
Den här appen går igenom din mediesamling och lägger till lämpliga taggar så att dina foton och din musik kategoriseras automatiskt.

* 📷 👪 Känner igen ansikten på kontaktfoton
* 📷 🏔 Känner igen djur, landskap, mat, fordon, byggnader och andra objekt
* 📷 🗼 Känner igen landmärken och monument
* 👂 🎵 Känner igen musikgenrer
* 🎥 🤸 Känner igen mänskliga handlingar i videor

⚡ Taggningen använder Nextclouds app för gemensamma taggar
  * 👂 Lyssna på musik som du har märkt upp med musikspelaren Audioplayer
  * 📷 Visa foton och videor som du har märkt upp med appen Foton

Modellstorlekar:

 * Objektigenkänning: 1 GB
 * Igenkänning av landmärken: 300 MB
 * Igenkänning av handlingar i videor: 50 MB
 * Igenkänning av musikgenrer: 50 MB

## Bedömning av etisk AI
### Objektigenkänning i foton: 🟢

Fördelar:
* programvaran för träning och inferens av modellen är öppen källkod
* den tränade modellen är fritt tillgänglig och kan därför köras lokalt
* träningsdata är fritt tillgängliga, vilket gör det möjligt att kontrollera och korrigera snedvridningar samt optimera prestanda och koldioxidutsläpp

### Ansiktsigenkänning i foton: 🟢

Fördelar:
* programvaran för träning och inferens av modellen är öppen källkod
* den tränade modellen är fritt tillgänglig och kan därför köras lokalt
* träningsdata är fritt tillgängliga, vilket gör det möjligt att kontrollera och korrigera snedvridningar samt optimera prestanda och koldioxidutsläpp

### Igenkänning av handlingar i videor: 🟢

Fördelar:
* programvaran för träning och inferens av modellen är öppen källkod
* den tränade modellen är fritt tillgänglig och kan därför köras lokalt
* träningsdata är fritt tillgängliga, vilket gör det möjligt att kontrollera och korrigera snedvridningar samt optimera prestanda och koldioxidutsläpp

## Bedömning av etisk AI
### Igenkänning av musikgenrer: 🟡

Fördelar:
* programvaran för träning och inferens av modellen är öppen källkod
* den tränade modellen är fritt tillgänglig och kan därför köras lokalt

Nackdelar:
* träningsdata är inte fritt tillgängliga, vilket begränsar utomståendes möjligheter att kontrollera och korrigera snedvridningar samt optimera modellens prestanda och koldioxidutsläpp

Läs mer om Nextclouds bedömning av etisk AI [i vår blogg](https://nextcloud.com/blog/nextcloud-ethical-ai-rating/).

Efter installationen kan du aktivera taggning i administratörsinställningarna.

Krav:
- PHP 7.4 eller senare
- Appen "collaborative tags" måste vara aktiverad
- För inbyggd körning:
  - Processor: x86 64-bitars med stöd för AVX-instruktioner
  - System med glibc (vanligtvis standard i Linux; FreeBSD, Alpine Linux och därmed även den officiella Docker-containern för Nextcloud och Nextcloud AIO använder inte sådana system)
- För körning med lägre prestanda (WASM-läge):
  - Processor: x86 64-bitars, arm64 eller armv7l (AVX krävs inte)
  - System med glibc eller musl (bland annat Alpine Linux, den officiella Docker-containern för Nextcloud och Nextcloud AIO)
- Cirka 4 GB ledigt RAM (om minnet knappt räcker bör du se till att det finns växlingsutrymme)

Appen skickar inga känsliga uppgifter till molntjänster eller liknande. All bearbetning sker på din Nextcloud-server med TensorFlow.js som körs i Node.js.'''
tr={
'TensorFlow WASM mode':'TensorFlow-läge med WASM',
'Recognize uses TensorFlow for running the machine learning models. Not all installations support TensorFlow, either because the CPU does not support AVX instructions, or because the platform is not x86 (ie. on a Raspberry Pi, which is ARM), or because the Operating System that your Nextcloud runs on (when using docker, then that is the OS within the docker image) does not come with GNU lib C (for example Alpine Linux, which is also used by Nextcloud AIO). In most cases, even if your installation does not support native TensorFlow operation, you can still run TensorFlow using WebAssembly (WASM) in Node.js. This is somewhat slower but still works.':'Recognize använder TensorFlow för att köra maskininlärningsmodellerna. Alla installationer stöder inte TensorFlow. Det kan bero på att processorn saknar stöd för AVX-instruktioner, att plattformen inte är x86 (till exempel Raspberry Pi, som använder ARM) eller att operativsystemet som Nextcloud körs på saknar GNU libc. När Nextcloud körs i Docker är det operativsystemet i avbildningen som avses. Alpine Linux, som även används av Nextcloud AIO, är ett exempel på ett sådant system. I de flesta fall går det ändå att köra TensorFlow med WebAssembly (WASM) i Node.js, även om installationen inte stöder TensorFlows inbyggda körning. Det går något långsammare, men fungerar fortfarande.',
'TensorFlow GPU mode':'TensorFlow-läge med GPU',
'Could not load TensorFlow WASM in Node.js. Something is wrong with your setup.':'Det gick inte att läsa in TensorFlow WASM i Node.js. Något är fel i konfigurationen.',
'TensorFlow WASM was loaded successfully into Node.js.':'TensorFlow WASM lästes in i Node.js.'}
for x in rows:
 if x['source'].startswith('Smart media tagging and face recognition'): tr[x['source']]=long
assert len(rows)==len(tr)==6 and {x['source'] for x in rows}==set(tr), (len(rows),len(tr))
targets=[{'id':x['id'],'key_id':x['key_id'],'source':x['source'],'target':tr[x['source']]} for x in rows]
(D/'recognize-targets.json').write_text(json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Recognize\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in targets:po += [f'msgctxt {q("Transifex ID: "+x["id"])}',f'msgid {q(x["source"])}',f'msgstr {q(x["target"])}','']
(D/'recognize-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
root=Element('tmx',version='1.4');SubElement(root,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(root,'body')
for x in targets:
 tu=SubElement(body,'tu',{'tuid':x['id']});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source'];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=x['target']
ElementTree(root).write(D/'recognize-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'recognize-targets.txt').write_text('\n'.join(x['id'] for x in targets)+'\n')
print('Prepared',len(targets),'reviewed targets')
