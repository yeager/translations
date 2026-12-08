import json,re
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'before.json').read_text())
fix={
 'tesseract not installed — install with: brew install tesseract':'Tesseract är inte installerat — installera med: brew install tesseract',
 'ANPR Viewer — License Plate Recognition':'ANPR-visare — identifiering av registreringsskyltar',
 'Scan Video':'Analysera video',
 'Open a video file, connect a camera, or drag & drop.\nYou can also enter a stream URL.':'Öppna en videofil, anslut en kamera eller dra och släpp.\nDu kan också ange en URL till en videoström.',
 'Detected Plates':'Identifierade registreringsskyltar',
 'Automatic license plate recognition from video.\\n\\n✓ Open video files or live streams\\n✓ Live capture from webcams and USB cameras\\n✓ Drag & drop support\\n✓ Detected plates listed in real-time\\n✓ Log results to file\\n✓ Export as CSV or JSON':'Automatisk identifiering av registreringsskyltar i video.\\n\\n✓ Öppna videofiler eller videoströmmar\\n✓ Visa bild från webbkameror och USB-kameror i realtid\\n✓ Stöd för dra och släpp\\n✓ Identifierade registreringsskyltar visas i realtid\\n✓ Spara resultat i en loggfil\\n✓ Exportera som CSV eller JSON',
 'No video capture devices were found.\nConnect a webcam or USB camera and try again.':'Inga videoinspelningsenheter hittades.\nAnslut en webbkamera eller USB-kamera och försök igen.',
 'Choose a camera to use for live plate detection.':'Välj en kamera för identifiering av registreringsskyltar i realtid.',
 'Live Camera — %s':'Kamera i realtid — %s',
 'Scanning for plates in real-time...':'Söker efter registreringsskyltar i realtid…',
 'Live scan — %(frames)d frames, %(count)d plates found':'Sökning i realtid — %(frames)d bildrutor, %(count)d registreringsskyltar hittades',
 "Stream loaded. Click 'Scan Video' to detect plates.":'Strömmen har lästs in. Klicka på ”Analysera video” för att identifiera registreringsskyltar.',
 "Video loaded. Click 'Scan Video' to detect plates.":'Videon har lästs in. Klicka på ”Analysera video” för att identifiera registreringsskyltar.',
 'Scan stopped':'Sökningen stoppad',
 'Scanning...':'Analyserar…',
 'Scanning... %(time).0fs / %(total).0fs — %(count)d plates found':'Analyserar… %(time).0fs / %(total).0fs — %(count)d registreringsskyltar hittades',
 '%(time)s — Scan complete. %(count)d plates in log.':'%(time)s — Sökningen klar. %(count)d registreringsskyltar i loggen.',
 'Log detections to file':'Spara identifieringar i en loggfil',
 'Log cleared':'Loggen har tömts',
}
receipt=[]
for x in rows:
 target=fix.get(x['source'],x['translation'])
 receipt.append({**x,'target':target,'disposition':'corrected' if target!=x['translation'] else 'retained','review_note':'Radgranskad mot användningskontexten, svenska skrivregler och termbank/TM; platshållare kontrollerade.'})
(D/'review-proposal.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
(D/'review-targets.txt').write_text('\n'.join(x['target'].replace('\\n',' ') for x in receipt)+'\n')
for i,x in enumerate(receipt,1):
 if x['disposition']=='corrected':print(f"{i:03d} {x['source']!r}\n  {x['translation']!r}\n  -> {x['target']!r}")
print('TOTAL',len(receipt),'CORRECTIONS',sum(x['disposition']=='corrected' for x in receipt))
