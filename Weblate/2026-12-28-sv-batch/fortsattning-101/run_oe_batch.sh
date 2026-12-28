#!/bin/bash
set -e
b=$1
n=$2
python3 prepare_oe_batch.py "$b"
python3 qa_oe_batch.py "$b"
l10n-lint --format json oe-batch-$b.po > oe-batch-$b-lint.json || true
python3 -c "import json;assert not json.load(open('oe-batch-$b-lint.json'))['errors']"
msgfmt --check -o /dev/null oe-batch-$b.po
python3 upload_oe_batch.py "$b"
python3 archive_local_round.py openExpress "oe-batch-$b*,*oe_batch.py" "$n"
