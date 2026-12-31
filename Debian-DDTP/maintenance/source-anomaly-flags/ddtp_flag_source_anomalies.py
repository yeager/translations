#!/usr/bin/env python3
"""Flag source anomalies for separate review without modifying translations."""
import json
import time
from ddtp_offline_review import connect
from ddtp_queue_correct_worker import sha

# Reviewed exact English revisions. A changed source must be assessed afresh.
ANOMALIES = {
 ('qml6-module-org-kde-kirigamiaddons-formcard',
  '3c442d534426ff624676facab209279ec42c51b70a0a5cba7d3267cd19b89393'):
  'Short description names formcard but the first sentence names treeview.',
 ('netavark',
  'd3dec6bb0b7986b65ac84b66b79e004f0abfd6c07cdf21a75523a1778235fac2'):
  'The phrase "designed to work with but" omits the object of "with".',
 ('libencode-locale-perl',
  '4793bfabd23f7cee9a16023dcefcef279d1a016326aea7f594d429a3d2371c62'):
  'The example describes encode as converting bytes to Unicode and decode as the reverse. Check the source examples against Encode documentation.',
}

def flag(db, anomalies=ANOMALIES):
 count=0
 with db:
  for (package,source),reason in anomalies.items():
   rows=db.execute("SELECT candidate,item,evidence FROM jobs WHERE package=? AND source=? AND status='local_compared'",
                   (package,source)).fetchall()
   for candidate,raw,evidence in rows:
    item=json.loads(raw)
    if sha(item['original_short'],item['original_long'])!=source:
     raise ValueError('Source hash mismatch: '+package)
    entry=json.loads(evidence or '{}')
    entry['source_anomaly']={'reason':reason,'flagged_at':time.time(),
                             'source_sha256':source,'requires_separate_review':True}
    count+=db.execute("UPDATE jobs SET status='manual_required',evidence=?,retry=0 WHERE package=? AND source=? AND candidate=? AND status='local_compared'",
                      (json.dumps(entry,ensure_ascii=False),package,source,candidate)).rowcount
 return count

if __name__=='__main__':
 db=connect()
 try:print('Flagged exact source revisions:',flag(db))
 finally:db.close()
