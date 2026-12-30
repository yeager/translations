#!/usr/bin/env python3
"""Capture current DDTSS text for an uncertain revision, without writing to DDTSS."""
import argparse,json,time
from pathlib import Path
from ddtp_queue_correct_worker import dc
from ddtp_send_parallel import digest
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--package',required=True)
 ap.add_argument('--output',type=Path,required=True)
 args=ap.parse_args()
 if args.output.exists():raise FileExistsError(args.output)
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'):raise RuntimeError('Session unavailable')
 page=client.get_review_page(args.package)
 result=dict(package=args.package,checked_at=time.time(),read_only=True,page=page,
             source_sha256=digest(page['short_orig'],page['long_orig']),
             candidate_sha256=digest(page['short_trans'],page['long_trans']))
 write_json(args.output,result)
 print(args.package,'owner',page['owner'],'captured',result['candidate_sha256'])
if __name__=='__main__':main()
