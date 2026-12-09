import json,urllib.request,time
from pathlib import Path
b=Path(__file__).parent;S=json.loads((b/'source.json').read_text());T=json.loads((b/'translations.json').read_text());ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={
720:('Förinställningar (*.json)','Korrekt och naturlig filtypstext.'),
721:('Exportera förinställning','Korrekt verbform i knapp/åtgärd.'),
722:('_Ta bort','Bevarar acceleratorn på svensk bokstav.'),
723:('Ta bort mapp?','Kort dialogrubrik.'),
724:('Ta bort förinställning?','Kort och konsekvent dialogrubrik.'),
725:('Vill du verkligen ta bort ”%s”?\nDet går inte att återställa borttagna objekt.','Bevarar radbrytningen och använder idiomatisk svenska.'),
726:('Pausa förhandsgranskning','Korrekt och konsekvent.'),
727:('Stoppa kodningsförhandsgranskning','Kortar och förtydligar.'),
728:('Spela upp förhandsgranskning','Naturlig uppspelningsåtgärd.'),
729:('Uppspelningsfel','Korrekt sammansättning.'),
730:('Det gick inte att spela upp videon. Mer information finns i aktivitetsloggen.','Naturligare svensk feltext.'),
731:('%s (ändrad)','Versalisering enligt svensk UI-stil.'),
732:('Tid:','Korrekt.'),
733:('Synkronisera ljud och bild','Förklarar A/V i gränssnittet.'),
734:('iPod 5G','Produktnamn lämnas oförändrat.'),
735:('%d:%d:%d:%d Beskärning\n%dx%d lagring, %dx%d visning\n%d:%d pixelproportion\n%s visningsbildförhållande','Behåller alla formatplatshållare och radbrytningar; använder HandBrake-termer.'),
736:('%s, bithastighet %d kbit/s','Svensk enhetsskrivning.'),
737:('%s, konstant kvalitet %.4g (%s)','Svenskt mellanrum före parentes.'),
738:(' (flera pass)','Svensk versalisering.'),
739:('%sFörinställning %s','Svensk term.'),
740:('%sJustering %s','Naturlig svensk term.'),
741:('%sProfil %s','Korrekt.'),
742:('%sNivå %s','Korrekt.'),
743:('\nKonstant bildfrekvens %s bilder/s','Svensk enhet och begrepp.'),
744:('\nMaximal bildfrekvens %s bilder/s (kan vara lägre)','Korrekt och naturlig.'),
745:('\nVariabel bildfrekvens %s bilder/s','Svensk enhet och begrepp.'),
746:('kbit/s','Svensk enhetssymbol.'),
747:('Väntar','Korrekt status.'),
748:('Slutförd','Korrekt status.'),
749:('Avbruten','Korrekt status.'),
750:('Misslyckad','Korrekt status.'),
751:('%d dag %02d:%02d:%02d','Svensk böjning.'),
752:('%d dagar %02d:%02d:%02d','Svensk böjning.'),
753:('B','Byteförkortning lämnas enligt källan.'),
754:('kB','Svensk enhetssymbol.'),
755:('MB','Internationell enhetssymbol.'),
756:('Inte tillgänglig','Korrekt status.'),
757:('Främmande ljudsökning','Följer etablerad HandBrake-term i termbanken.'),
758:('Koda','Korrekt åtgärd.'),
759:('Analyspass för kodning','Förtydligar funktion.'),
760:('Slutpass för kodning','Förtydligar funktion.'),
761:('Fel','Korrekt.'),
762:('pass %d av %d\n%s','Bevarar radbrytning och platshållare.'),
763:('Söker igenom titel','Tydligare än att söka en titel.'),
764:('Kodning pågår','Korrekt status.'),
765:('Okänd','Korrekt.'),
766:('Exportera kö','Korrekt åtgärd.'),
767:('Importera kö','Korrekt åtgärd.'),
768:('Lite diskutrymme: kodningen har pausats','Naturlig systemvarning.'),
769:('Målfilssystemet är nästan fullt: %s ledigt.\nMål: %s\nKodningen kan bli ofullständig om du fortsätter.','Bevarar radbrytningar och klargör konsekvensen.'),
770:('Återuppta, jag har åtgärdat problemet','Naturlig svensk knapptext.'),
771:('Återuppta, fråga inte igen','Kort och idiomatiskt.'),
772:('Ta bort objekt som bearbetas?','Kort dialogrubrik.'),
773:('Avbryt och ta bort','Korrekt åtgärd.'),
774:('Stoppa','Svensk imperativform.'),
775:('Stoppa kodningen','Korrekt åtgärd.'),
776:('S_toppa kodningen','Bevarar accelerator-markeringen.'),
777:('Återuppta','Korrekt åtgärd.'),
778:('Återuppta kodningen','Korrekt åtgärd.'),
779:('_Återuppta kodningen','Bevarar acceleratorn.'),
780:('Förskjutning: %d ms','Svensk enhetsskrivning.'),
781:('Inbränd i videon','Korrekt.'),
782:('Genomströmning','Etablerad HandBrake-term.'),
783:('Standard','Korrekt.'),
784:('Lägg till undertexter','Korrekt.'),
785:('Föredraget språk: %s','Korrekt.'),
786:('Lägg till undertextspåret %s om standardljudet inte är %s','Gör syntaxen naturlig.'),
787:('Lägg till ett undertextspår om standardljudet inte är ditt föredragna språk','Tydligare svensk formulering.'),
788:('Ogiltig målmapp','Tydligare än destination i filhanteringssammanhang.'),
789:('”%s” är inte en giltig mapp.','Svenska citattecken och avslutande punkt.'),
790:('”%s” är inte en skrivbar mapp.','Svenska citattecken och naturlig formulering.'),
791:('Skriva över filen?','Kort dialogrubrik.'),
792:('Filen ”%s” finns redan.\nVill du skriva över den?','Svenska citattecken och bibehållen radbrytning.'),
793:('Mål: %s\n\nEtt annat köat jobb använder samma mål.\nVill du skriva över filen?','Naturlig text och bibehållna styckeindelningar.'),
794:('Dubbletter av målfiler har identifierats. De läggs inte till i kön.','Tar bort onödig upprepning.'),
795:('Välj den här titeln för att lägga till den i kön.\n','Naturligare formulering.'),
796:('Ingen titel','Korrekt.'),
797:('En annan titel har samma målfilsnamn.\nDen här titeln läggs inte till i kön förrän du\nändrar utdatafilens namn.\n','Korrigerar villkorsmeningen och bevarar radbrytningarna.'),
798:('OK','Korrekt.'),
799:('Det går inte att lägga till titlar','Naturlig svensk feltext.'),
800:('Filnamnen är inte unika. Välj\nett unikt målfilnamn för varje titel.','Bevarar radbrytningen och gör instruktionen idiomatisk.'),
801:('Ytterligare avancerade argument som kan skickas till videokodaren.','Korrekt fackterm.'),
802:('Den fullständiga listan över kodarparametrar:','Förtydligar encoder i sammanhanget.'),
803:('Varning: förlustfri','Svensk versalisering.'),
804:('Medieomkodare','Korrekt.'),
805:('Omkodar DVD, Blu-ray och andra medier','Korrigerar svensk pluralform.'),
806:('Formatkonverterare;Videokodare;','Korrigerar stavning och svensk term.'),
}
tok=next(x.split('=',1)[1] for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for i in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=h),timeout=45) as f:return json.load(f)['data']
  except Exception as e:
   if getattr(e,'code',None) not in (429,500,502,503,504) or i==7:raise
   time.sleep(min(2+i,8))
reviews=[];receipts=[]
for src in S:
 a=src['attributes'];n=a['appearance_order']
 if not 720<=n<=806:continue
 sid=src['id'];rid=sid+':l:sv_SE';url='https://rest.api.transifex.com/resource_translations/'+rid;old=(ts[sid]['attributes'].get('strings') or {}).get('other','');new,comment=M[n];status='unchanged'
 if old!=new:
  cur=get(url);curstr=(cur['attributes'].get('strings') or {}).get('other','')
  if curstr not in (old,new):raise SystemExit(f'Concurrent translation change at {n}')
  if curstr!=new:
   req=urllib.request.Request(url,data=json.dumps({'data':{'id':rid,'type':'resource_translations','attributes':{'strings':{'other':new}}}},ensure_ascii=False).encode(),headers=h,method='PATCH')
   try:
    with urllib.request.urlopen(req,timeout=45) as f:status=f.status
   except Exception as e:status=getattr(e,'code',None)
  rb=get(url);verified=(rb['attributes'].get('strings') or {}).get('other','')==new
  receipts.append({'order':n,'id':rid,'before':old,'after':new,'status':status,'verified':verified,'readback':rb})
 reviews.append({'order':n,'id':rid,'source':a.get('strings',{}).get('other',''),'target_before':old,'target_after':new,'comment':comment,'manual_reviewed':True,'transifex_review_flag_unchanged':True})
if len(reviews)!=87:raise SystemExit(f'Expected 87 rows, got {len(reviews)}')
if any(not r['verified'] for r in receipts):raise SystemExit('API readback verification failed')
(b/'review-720-806.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2)+'\n');(b/'api-receipt-720-806.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(reviews),'changed',len(receipts),'readback_verified',sum(x['verified'] for x in receipts))
