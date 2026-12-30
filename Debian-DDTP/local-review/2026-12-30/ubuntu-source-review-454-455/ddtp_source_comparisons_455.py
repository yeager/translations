"""Preserve the exact OKI printer model list while translating prose."""
import json
from pathlib import Path
from ddtp_source_comparisons_446 import wrap

source = json.loads(Path(__file__).with_name('DDTP-ubuntu-source-review-455.json').read_text())[0]
models = source['original_long'].split('This driver is known to support these printers:',1)[1].split('\n .\n',1)[0].strip('\n')
REVIEW={
 'printer-driver-oki':('Skrivardrivrutin för OKI Data-skrivare',
   wrap('CUPS-filter och drivrutiner med stöd för OKI Data-skrivare.')+'\n .\n'+
   wrap('Den här drivrutinen har stöd för följande skrivare:')+'\n'+models+'\n .\n'+
   wrap('Det här paketet innehåller CUPS-filterdrivrutinen och PPD-filerna för skrivarna som stöds.'))
}
