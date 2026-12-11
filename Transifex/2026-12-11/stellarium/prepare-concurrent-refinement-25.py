import gzip,json
from pathlib import Path
import polib
ROOT=Path(__file__).parent
rows=json.load(gzip.open(ROOT/'live-rows.json.gz','rt',encoding='utf-8'))
R={}
def add(src,tgt): R[src]=tgt
add('Matvei M.; Russian astronomer (1826-1866).','Matvei M.; rysk astronom (1826–1866).')
add('Erik; Russian geochemist (1936-2020).','Erik; rysk geokemist (1936–2020).')
add('”Lake of Hatred.”','”Hatets sjö.”')
add('Larry A.; American chemist, geochemist (1934-2005).','Larry A.; amerikansk kemist och geokemist (1934–2005).')
add("Chief cook for Charlemagne's army; he guarded Ganelon after Ganelon's treachery was discovered.",'Huvudkock i Karl den stores armé; han bevakade Ganelon när hans förräderi hade avslöjats.')
add('Greek god of the north wind.','Grekisk gud för nordanvinden.')
add('Anders Johan; Swedish-Russian mathematician, astronomer (1740-1784).','Anders Johan; svensk-rysk matematiker och astronom (1740–1784).')
add('Former town in Japan.','Tidigare stad i Japan.')
add('Greek; one of three Fates.','Grekisk mytologi: en av de tre moirerna.')
add('Hopi potter (c. 1860-1942).','Hopi-keramiker (ca 1860–1942).')
add('Pierre Simon; French mathematician, astronomer (1749-1827).','Pierre Simon; fransk matematiker och astronom (1749–1827).')
add('Daughter-in-law of Europa, wife of King Minos (Europa’s son by Zeus), mother of the Minotaur.','Svärdotter till Europa, hustru till kung Minos (Europas son med Zeus) och mor till Minotauros.')
add('Aleksandra; Russian explorer (1843-1893).','Aleksandra; rysk upptäcktsresande (1843–1893).')
add('Named for range in the Balkans.','Uppkallad efter en bergskedja på Balkan.')
add('Oswald Theodore; Canadian doctor (1877-1955).','Oswald Theodore; kanadensisk läkare (1877–1955).')
add('Mikhail Antonovich; Soviet geologist (1883-1939).','Mikhail Antonovich; sovjetisk geolog (1883–1939).')
add('Cherokee moon deity.','Mångudom i Cherokee-traditionen.')
add('Harlan James Smith; American astronomer (1924-1991).','Harlan James Smith; amerikansk astronom (1924–1991).')
add('Vasilij Pavlovich; Russian astronomer (1828-1915).','Vasilij Pavlovich; rysk astronom (1828–1915).')
add('Assyro-Babylonian; terrestrial-world home of Lakhmu and Lakhamu.','Assyrisk-babylonisk mytologi: hemvist i den jordiska världen för Lakhmu och Lakhamu.')
add('Roman goddess of old age.','Romersk gudinna för ålderdomen.')
add('Father of Euryalos.','Far till Euryalos.')
add('Thomas; British astronomer (1621-1689).','Thomas; brittisk astronom (1621–1689).')
add('Charles; Italian-born Scottish astronomer (1819-1900).','Charles; skotsk astronom, född i Italien (1819–1900).')
add('Uzbek “Alpamysh” epic tale heroine.','Uzbekisk hjältinna i det episka verket ”Alpamysh”.')
assert len(R)==25,len(R)
by_source={}
for r in rows:
    if r['resource']=='stellarium-planetary-features (master)' and r['reviewed'] is False:
        src=next(iter(r['source_forms'].values()),'')
        if src in R: by_source[src]=r
missing=set(R)-set(by_source)
if missing: raise SystemExit(f'Missing/currently reviewed source rows: {missing}')
out=[]
po=polib.POFile(); po.metadata={'Project-Id-Version':'Stellarium','PO-Revision-Date':'2026-12-11 14:10+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for src,tgt in R.items():
 r=by_source[src]; source_id=r['source_id']; tid=r['translation_id']; current=next(iter(r['target_forms'].values()),'')
 item={'translation_id':tid,'resource_string_id':source_id,'source':src,'current_target':current,'target':tgt,'reviewed':True,'context':r.get('context',''),'source_forms':r['source_forms'],'target_forms':r['target_forms']}
 out.append(item)
 po.append(polib.POEntry(msgid=src,msgstr=tgt,comment='Context: '+(r.get('context') or '')))
(ROOT/'planetary-features-batch-008-candidate.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
po.save(str(ROOT/'planetary-features-batch-008.sv.po'))
print('prepared',len(out),'rows; changed targets',sum(x['target']!=x['current_target'] for x in out))
for x in out: print(x['source'],' => ',x['target'])
