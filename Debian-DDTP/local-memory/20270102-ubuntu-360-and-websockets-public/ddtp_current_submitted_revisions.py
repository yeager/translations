"""Resolve the latest verified owner revision, including targeted corrections."""
import hashlib, json, re
from pathlib import Path
from ddtp_submitted_batch_index import submitted_batch_index
from ddtp_queue_correct_worker import candidate_sha, sha

def merge_targeted(records, rows, batch, receipts):
    proposals={r['package']:r for r in batch}
    for receipt in receipts:
        name=receipt.get('package')
        row=proposals.get(name)
        prior=records.get(name)
        previous=rows.get(name)
        if (not row or not prior or not previous or receipt.get('status')!='saved'
            or receipt.get('account')!='yeager' or receipt.get('owner_after')!='yeager'
            or receipt.get('timestamp',0)<=prior.get('timestamp',0)
            or row.get('source_sha256')!=prior.get('source_sha256')
            or sha(row['original_short'],row['original_long'])!=row['source_sha256']
            or receipt.get('source_sha256')!=row['source_sha256']
            or receipt.get('candidate_sha256')!=candidate_sha(row)
            or row.get('previous_sha256')!=candidate_sha(previous)
            or receipt.get('old_translation_sha256',candidate_sha(previous))!=candidate_sha(previous)
            or not prior.get('description_id')
            or receipt.get('description_id',prior['description_id'])!=prior['description_id']
            or row.get('description_id',prior['description_id'])!=prior['description_id']):
            continue
        records[name]=dict(receipt,status='saved_verified',description_id=prior['description_id'])
        rows[name]=dict(row,description_id=prior['description_id'])
    return records,rows


def merge_lua_raw_source_correction(records, rows, row, receipt, name='lua5.1'):
    """Import a named correction when raw source differs by one leading space."""
    prior, old = records.get(name, {}), rows.get(name)
    if not old or row.get('package') != name or receipt.get('package') != name:
        return False
    old_sha = sha(old['original_short'], old['original_long'])
    new_sha = sha(row['original_short'], row['original_long'])
    proof = row.get('canonical_equivalence_proof', {})
    if (old.get('package') != name or prior.get('source_sha256') != old_sha
        or old.get('source_sha256') != old_sha or row.get('source_sha256') != new_sha
        or old['original_short'] != row['original_short']
        or old['original_long'] != ' ' + row['original_long']
        or row['original_long'].startswith(' ')
        or proof.get('previous_source_sha256') != old_sha
        or proof.get('canonical_short_equal') is not True
        or proof.get('canonical_long_equal') is not True
        or not prior.get('description_id')
        or row.get('description_id') != prior['description_id']
        or old.get('description_id', prior['description_id']) != prior['description_id']
        or receipt.get('description_id', prior['description_id']) != prior['description_id']
        or row.get('previous_sha256') != candidate_sha(old)
        or receipt.get('old_translation_sha256') != candidate_sha(old)
        or receipt.get('status') != 'saved' or receipt.get('account') != 'yeager'
        or receipt.get('owner_before') != 'yeager' or receipt.get('owner_after') != 'yeager'
        or receipt.get('source_sha256') != new_sha
        or receipt.get('candidate_sha256') != candidate_sha(row)
        or receipt.get('timestamp', 0) <= prior.get('timestamp', 0)):
        return False
    records[name] = dict(receipt, status='saved_verified', description_id=prior['description_id'])
    rows[name] = dict(row, description_id=prior['description_id'])
    return True


def import_lua_raw_source_correction(root, records, rows, stem='DDTP-targeted-live-priority-469', name='lua5.1'):
    batch = root / (stem + '.json')
    journal = root / (stem + '.jsonl')
    report = root / (stem + '-alla-granskningar.json')
    if not all(p.exists() for p in (batch, journal, report)):
        return
    raw = batch.read_bytes()
    qa = json.loads(report.read_text())
    if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
        return
    checks = {q['package']: q for q in qa['rows']}
    proposals = {r['package']: r for r in json.loads(raw)}
    for receipt in map(json.loads, journal.read_text().splitlines()):
        row = proposals.get(receipt.get('package'))
        if not row:
            continue
        q = checks.get(row['package'], {})
        if (q.get('all_five_reports_current') and not q.get('lint_errors')
            and q.get('source_sha256') == row.get('source_sha256')
            and q.get('candidate_sha256') == candidate_sha(row)):
            merge_lua_raw_source_correction(records, rows, row, receipt, name)


def merge_signed_live_correction(records, rows, row, receipt, old):
    """Import only an exact signed-source correction with verified owner readback."""
    from ddtp_queue_review_corrected import canon
    name = row.get('package')
    if (not name or old.get('package') != name
        or receipt.get('package') != name or receipt.get('status') != 'saved'
        or receipt.get('account') != 'yeager' or receipt.get('owner_after') != 'yeager'
        or not row.get('description_id') or receipt.get('description_id') != row['description_id']
        or canon(old.get('original_short', '')) != canon(row['original_short'])
        or canon(old.get('original_long', '')) != canon(row['original_long'])
        or sha(row['original_short'], row['original_long']) != row.get('source_sha256')
        or receipt.get('source_sha256') != row.get('source_sha256')
        or receipt.get('candidate_sha256') != candidate_sha(row)
        or row.get('signed_previous_sha256') != candidate_sha(old)
        or row.get('previous_sha256') != row.get('translation_sha256')
        or receipt.get('previous_sha256') != row.get('previous_sha256')
        or receipt.get('timestamp', 0) <= records.get(name, {}).get('timestamp', 0)):
        return False
    if name in rows and candidate_sha(rows[name]) != row['previous_sha256']:
        return False
    records[name] = dict(receipt, status='saved_verified')
    rows[name] = row
    return True


def import_signed_live_corrections(root, records, rows):
    for log in sorted(root.glob('DDTP-signed-live-correction-*.jsonl')):
        if not re.fullmatch(r'DDTP-signed-live-correction-\d{3}\.jsonl', log.name):
            continue
        batch = log.with_suffix('.json')
        report = batch.with_name(batch.stem+'-alla-granskningar.json')
        if not batch.exists() or not report.exists():
            continue
        raw = batch.read_bytes()
        qa = json.loads(report.read_text())
        if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
            continue
        checks = {r['package']: r for r in qa['rows']}
        receipts = [json.loads(x) for x in log.read_text().splitlines() if x.strip()]
        for row in json.loads(raw):
            q = checks.get(row['package'], {})
            if (not q.get('all_five_reports_current') or q.get('lint_errors')
                or q.get('source_sha256') != row.get('source_sha256')
                or q.get('candidate_sha256') != candidate_sha(row)):
                continue
            inv = root / '.ddtp-signed-qa' / row['release_sha256'] / row['signed_inventory']
            invraw = inv.read_bytes()
            if hashlib.sha256(invraw).hexdigest() != row['signed_inventory_sha256']:
                continue
            old = next((r for r in json.loads(invraw) if r['package'] == row['package']), {})
            for receipt in receipts:
                merge_signed_live_correction(records, rows, row, receipt, old)


def merge_signed_force_correction(records, rows, row, receipt, old):
    """Import a verified signed-source save, including previously published descriptions."""
    name = row.get('package')
    prior = records.get(name, {})
    previous = rows.get(name)
    if (not name or old.get('package') != name or receipt.get('package') != name
        or receipt.get('status') != 'saved_verified' or receipt.get('account') != 'yeager'
        or not receipt.get('description_id')
        or receipt.get('source_sha256') != row.get('source_sha256')
        or sha(row['original_short'], row['original_long']) != row.get('source_sha256')
        or old.get('source_sha256') != row.get('source_sha256')
        or candidate_sha(old) != row.get('signed_previous_sha256')
        or receipt.get('candidate_sha256') != candidate_sha(row)
        or receipt.get('timestamp', 0) <= prior.get('timestamp', 0)):
        return False
    # A force correction starts from the signed description. An older local
    # pending revision may differ from that signed text. The verified save
    # readback, same description/source and newer timestamp supersede it.
    if previous:
        older_than_verified_attempt = (prior.get('timestamp', float('inf'))
            < receipt.get('attempt_started_at', 0) <= receipt.get('timestamp', 0))
        same_revision = (prior.get('source_sha256') == row['source_sha256']
                         and candidate_sha(previous) == row['signed_previous_sha256'])
        # Legacy archive receipts have no timestamp. A later exact signed
        # save can supersede that baseline; every live consumer rechecks text.
        legacy_baseline = prior.get('_legacy_archive_baseline') is True
        if (prior.get('description_id') != receipt['description_id']
            or not (same_revision or older_than_verified_attempt or legacy_baseline)):
            return False
    records[name] = receipt
    rows[name] = dict(row, description_id=receipt['description_id'])
    return True


def import_signed_force_corrections(root, records, rows):
    journal = root/'DDTP-signed-force-submissions.jsonl'
    if not journal.exists():
        return
    receipts = [json.loads(s) for s in journal.read_text().splitlines() if s.strip()]
    batches = [p for p in sorted(root.glob('DDTP-signed-qa-fixes-???.json'))
               if re.fullmatch(r'DDTP-signed-qa-fixes-\d{3}\.json', p.name)]
    special = ('DDTP-signed-notify-correction-001.json',
               'DDTP-signed-terminology-correction-002.json',
               'DDTP-signed-terminology-correction-003.json',
               'DDTP-signed-paragraph-unique-001.json')
    batches.extend(root / name for name in special if (root / name).exists())
    for batch in batches:
        report = batch.with_name(batch.stem+'-alla-granskningar.json')
        if not report.exists():
            continue
        raw = batch.read_bytes()
        qa = json.loads(report.read_text())
        if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
            continue
        checks = {q['package']: q for q in qa['rows']}
        for row in json.loads(raw):
            q = checks.get(row['package'], {})
            if batch.name in special:
                # Only resolve the independently reviewed predecessor for a
                # matching verified save. Unfinished comparisons stay out.
                if (not q.get('all_five_reports_current') or q.get('lint_errors')
                    or q.get('source_sha256') != row.get('source_sha256')
                    or q.get('candidate_sha256') != candidate_sha(row)
                    or not any(r.get('status') == 'saved_verified'
                               and r.get('package') == row['package']
                               and r.get('source_sha256') == row.get('source_sha256')
                               and r.get('candidate_sha256') == candidate_sha(row)
                               for r in receipts)):
                    continue
                from ddtp_historical_signed_predecessors import historical_predecessor
                try:
                    old = historical_predecessor(root, batch, row)
                except (ValueError, KeyError, StopIteration, FileNotFoundError):
                    continue
                row = dict(row, signed_previous_sha256=row['previous_candidate_sha256'])
                for receipt in receipts:
                    if receipt.get('status') == 'saved_verified':
                        starts = [r.get('timestamp', 0) for r in receipts
                                  if r.get('status') == 'attempt_started'
                                  and all(r.get(k) == receipt.get(k) for k in
                                          ('package', 'source_sha256', 'candidate_sha256', 'account', 'description_id'))
                                  and r.get('timestamp', 0) <= receipt.get('timestamp', 0)]
                        if starts:
                            receipt = dict(receipt, attempt_started_at=max(starts))
                        merge_signed_force_correction(records, rows, row, receipt, old)
                continue
            release = row.get('release_sha256', '')
            inventory = row.get('signed_inventory', '')
            if (not re.fullmatch(r'[0-9a-f]{64}', release)
                or not re.fullmatch(r'DDTP-signed-qa-inventory-\d{3}\.json', inventory)
                or not q.get('all_five_reports_current') or q.get('lint_errors')
                or q.get('source_sha256') != row.get('source_sha256')
                or q.get('candidate_sha256') != candidate_sha(row)):
                continue
            path = root/'.ddtp-signed-qa'/release/inventory
            if not path.exists():
                continue
            inv = path.read_bytes()
            if hashlib.sha256(inv).hexdigest() != row.get('signed_inventory_sha256'):
                continue
            old = next((r for r in json.loads(inv) if r['package'] == row['package']), {})
            for receipt in receipts:
                if receipt.get('status') != 'saved_verified':
                    continue
                starts = [r.get('timestamp', 0) for r in receipts
                          if r.get('status') == 'attempt_started'
                          and r.get('package') == receipt.get('package')
                          and r.get('source_sha256') == receipt.get('source_sha256')
                          and r.get('candidate_sha256') == receipt.get('candidate_sha256')
                          and r.get('account') == receipt.get('account')
                          and r.get('description_id') == receipt.get('description_id')
                          and r.get('timestamp', 0) <= receipt.get('timestamp', 0)]
                if starts:
                    receipt = dict(receipt, attempt_started_at=max(starts))
                merge_signed_force_correction(records, rows, row, receipt, old)

def merge_websockets_owner_recovery(records, rows, row, receipt):
    """Follow one exact verified yeager owner edit from the prior live revision."""
    name = 'python3-websockets'
    prior, previous = records.get(name, {}), rows.get(name)
    if (row.get('package') != name or not previous
        or receipt.get('package') != name or receipt.get('status') != 'saved_verified'
        or receipt.get('owner_after') != 'yeager' or receipt.get('review_count_before') != 0
        or receipt.get('description_id') != 330041 or prior.get('description_id') != 330041
        or row.get('description_md5') != '03d4167229868aa289f6f4f6aabf74fb'
        or receipt.get('source_sha256') != row.get('source_sha256')
        or sha(row['original_short'],row['original_long']) != row.get('source_sha256')
        or prior.get('source_sha256') != row.get('source_sha256')
        or previous.get('source_sha256') != row.get('source_sha256')
        or receipt.get('old_candidate_sha256') != candidate_sha(previous)
        or receipt.get('candidate_sha256') != candidate_sha(row)
        or receipt.get('candidate_sha256') == receipt.get('old_candidate_sha256')
        or receipt.get('timestamp',0) <= prior.get('timestamp',0)):
        return False
    records[name] = dict(receipt)  # Keep actual receipt fields; do not synthesize account or votes.
    rows[name] = dict(row,description_id=330041)
    return True


def verify_websockets_saved_historical(root, batch, qa, row):
    """Validate the saved 602 against pinned and current signed revisions.

    A release rollover must not erase a verified owner save when the exact
    English and signed Swedish predecessor still exist in the new release.
    """
    from ddtp_verify_offline_signed import verify
    from ddtp_signed_published_sources import signed_pairs
    if (row.get('release_sha256') != 'aa30677b74fcabf37802a6be16bacf22febfac56755198cbb15d48648d5f2c7a'
        or row.get('package') != 'python3-websockets'
        or row.get('description_md5') != '03d4167229868aa289f6f4f6aabf74fb'):
        return False
    inventory = root/'.ddtp-signed-qa'/row['release_sha256']/row.get('signed_inventory','')
    if not inventory.is_file():
        return False
    raw = inventory.read_bytes()
    if hashlib.sha256(raw).hexdigest() != row.get('signed_inventory_sha256'):
        return False
    pinned = [r for r in json.loads(raw) if r.get('package') == row['package']
              and r.get('description_md5') == row['description_md5']]
    if len(pinned) != 1:
        return False
    old = pinned[0]
    if (old.get('source_sha256') != row.get('source_sha256')
        or sha(old['original_short'],old['original_long']) != row['source_sha256']
        or candidate_sha(old) != row.get('signed_previous_sha256')):
        return False
    try:
        reviewed = verify(batch.parent, {row['description_md5']:old},
                          row['release_sha256'], qa['linter_revision'], '602')
        current = signed_pairs().get(row['description_md5'])
    except (ValueError, KeyError, StopIteration, FileNotFoundError):
        return False
    return (reviewed == row and current is not None
            and current.get('source_sha256') == row['source_sha256']
            and sha(current['original_short'],current['original_long']) == row['source_sha256']
            and candidate_sha(current) == row['signed_previous_sha256'])


def import_websockets_owner_recovery(root, records, rows):
    """Import only the reviewed 602 save after its exact prewrite refusal chain."""
    batch = root/'.ddtp-signed-qa/staged-602/DDTP-signed-qa-fixes-602.json'
    qa_path = batch.with_name(batch.stem+'-alla-granskningar.json')
    journal = root/'DDTP-websockets-602-owner-recovery.jsonl'
    if not all(p.exists() for p in (batch,qa_path,journal)):
        return False
    raw = batch.read_bytes()
    batch_rows = json.loads(raw)
    if len(batch_rows) != 1:
        return False
    row = batch_rows[0]
    qa = json.loads(qa_path.read_text())
    checks = qa.get('rows', [])
    if (qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest()
        or qa.get('total') != 1 or qa.get('all_five_reports_current') != 1
        or qa.get('lint_errors') or qa.get('lint_warnings') or qa.get('surface_validation_errors')
        or qa.get('tools') != ['svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology']
        or len(checks) != 1 or not checks[0].get('all_five_reports_current')
        or checks[0].get('lint_errors') or checks[0].get('lint_warnings')
        or (checks[0].get('package'),checks[0].get('source_sha256'),checks[0].get('candidate_sha256'))
           != (row.get('package'),row.get('source_sha256'),candidate_sha(row))
        or not all(checks[0].get('tools_current',{}).get(t) is True for t in qa['tools'])):
        return False
    if not verify_websockets_saved_historical(root,batch,qa,row):
        return False
    chain = [json.loads(line) for line in journal.read_text().splitlines() if line.strip()]
    if (len(chain) != 5 or [r.get('status') for r in chain] !=
        ['attempt_started','needs_check','prewrite_refused','attempt_started','saved_verified']):
        return False
    identity = ('python3-websockets',row['source_sha256'],candidate_sha(row),330041)
    if (any(tuple(r.get(k) for k in ('package','source_sha256','candidate_sha256','description_id'))
            != identity for r in chain)
        or any(r.get('old_candidate_sha256') != chain[0].get('old_candidate_sha256') for r in chain)
        or chain[1].get('error') != 'python3-websockets: candidate paragraph structure differs from source'
        or chain[2].get('reason') != 'verified_prewrite_paragraph_check'
        or chain[2].get('account_action') is not False
        or not all(chain[i].get('timestamp',0) < chain[i+1].get('timestamp',0)
                   for i in range(len(chain)-1))):
        return False
    return merge_websockets_owner_recovery(records,rows,row,chain[-1])


def import_codex_owner_corrections(root, records, rows):
    """Follow verified, separately compared owner edits in revision order."""
    pending=[]
    for journal in sorted(root.glob('DDTP-codex-*-submissions.jsonl')):
        stem=journal.name.removesuffix('-submissions.jsonl')
        batch=root/(stem+'.json')
        report=root/(stem+'-alla-granskningar.json')
        evidence=root/(stem+'-evidence.json')
        if not all(p.exists() for p in (batch,report,evidence)):
            continue
        try:
            raw=batch.read_bytes()
            qa=json.loads(report.read_text())
            if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
                continue
            checks={q['package']:q for q in qa['rows']}
            proofs={q['package']:q for q in json.loads(evidence.read_text())}
            receipts=[json.loads(line) for line in journal.read_text().splitlines() if line.strip()]
            for row in json.loads(raw):
                name=row['package']; q=checks.get(name,{}); proof=proofs.get(name,{})
                if (not q.get('all_five_reports_current') or q.get('lint_errors')
                    or q.get('source_sha256') != row.get('source_sha256')
                    or q.get('candidate_sha256') != candidate_sha(row)
                    or proof.get('method') != 'local_assistant_source_comparison'
                    or not proof.get('note')
                    or proof.get('source_sha256') != row.get('source_sha256')
                    or proof.get('candidate_sha256') != candidate_sha(row)
                    or sha(row['original_short'],row['original_long']) != row.get('source_sha256')):
                    continue
                for receipt in receipts:
                    if (receipt.get('package') == name
                        and (receipt.get('status') == 'saved_verified' or
                             (receipt.get('status') == 'observed_live_verified'
                              and receipt.get('owner_after') == 'yeager'
                              and receipt.get('readback_at', 0) > 0))
                        and receipt.get('account') == 'yeager'
                        and receipt.get('source_sha256') == row['source_sha256']
                        and receipt.get('candidate_sha256') == candidate_sha(row)
                        and receipt.get('description_id')):
                        pending.append((receipt,row,proof))
        except (OSError,ValueError,KeyError,TypeError):
            continue
    for receipt,row,proof in sorted(pending,key=lambda x:x[0].get('timestamp',0)):
        name=row['package']; old=rows.get(name); prior=records.get(name,{})
        previous_matches = bool(old and proof.get('previous_candidate_sha256') == candidate_sha(old))
        # A verified owner edit can supersede an unindexed live revision.
        # Require the exact prior text and the server-checked pre-write hash.
        live_before = proof.get('live_before', {})
        if (not previous_matches and receipt.get('status') == 'saved_verified'
            and receipt.get('owner_before') == receipt.get('owner_after') == 'yeager'
            and receipt.get('old_translation_sha256') == proof.get('previous_candidate_sha256')
            and isinstance(live_before, dict)
            and 'candidate_short' in live_before and 'candidate_long' in live_before
            and candidate_sha(live_before) == receipt.get('old_translation_sha256')):
            previous_matches = True
        if (not old or prior.get('description_id') != receipt['description_id']
            or prior.get('source_sha256') != row['source_sha256']
            or not previous_matches
            or receipt.get('timestamp',0) <= prior.get('timestamp',0)):
            continue
        records[name]=receipt
        rows[name]=dict(row,description_id=receipt['description_id'])


def current_submitted_index(root: Path):
    records,rows=submitted_batch_index(root)
    for name,record in list(records.items()):
        if 'timestamp' not in record:
            records[name]=dict(record,_legacy_archive_baseline=True)
    import_zlib_observed_legacy(root,records,rows)
    # Existing owner observations must precede corrections based on them.
    from ddtp_existing_queue_index import import_existing_queue
    import_existing_queue(root,records,rows)
    for path in sorted(root.glob('DDTP-targeted-live-priority-*.jsonl')):
        if not re.fullmatch(r'DDTP-targeted-live-priority-\d{3}\.jsonl',path.name):
            continue
        batch=path.with_suffix('.json')
        report=batch.with_name(batch.stem+'-alla-granskningar.json')
        if not batch.exists() or not report.exists(): continue
        raw=batch.read_bytes()
        qa=json.loads(report.read_text())
        if qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest(): continue
        checks={r['package']:r for r in qa['rows']}
        proposals=[r for r in json.loads(raw) if
                   checks.get(r['package'],{}).get('all_five_reports_current')
                   and not checks[r['package']].get('lint_errors')
                   and checks[r['package']].get('source_sha256')==r.get('source_sha256')
                   and checks[r['package']].get('candidate_sha256')==candidate_sha(r)]
        merge_targeted(records,rows,proposals,
                       [json.loads(x) for x in path.read_text().splitlines() if x.strip()])
    import_lua_raw_source_correction(root, records, rows)
    import_lua_raw_source_correction(root, records, rows, 'DDTP-targeted-live-priority-482', 'libkf6holidays-data')
    import_targeted_owner_correction(root, records, rows,
        'DDTP-targeted-live-intel-vaapi', {'intel-media-va-driver'})
    import_targeted_owner_correction(root, records, rows,
        'DDTP-targeted-live-sort-naturally', {'libsort-naturally-perl'})
    import_targeted_owner_correction(root, records, rows,
        'DDTP-targeted-live-plasma-widgets', {'plasma-widgets-addons'})
    import_targeted_owner_correction(root, records, rows,
        'DDTP-targeted-live-desktop-list-fixes',
        {'dolphin','kwayland6-data','libeditorconfig0','libxcb-dpms0'})
    import_targeted_owner_correction(root, records, rows,
        'DDTP-targeted-live-locker-kleo-data', {'libkleo-data','light-locker'})
    import_targeted_owner_correction(root, records, rows,
        'DDTP-targeted-live-typing', {'python3-typing-extensions'})
    import_targeted_owner_correction(root, records, rows,
        'DDTP-targeted-live-kf5config-data', {'libkf5config-data'})
    import_targeted_owner_correction(root, records, rows,
        'DDTP-targeted-live-held-network-001', {'containernetworking-plugins', 'wireguard-tools'})
    import_targeted_owner_correction(root, records, rows,
        'DDTP-targeted-live-held-network-002', {'containernetworking-plugins'})
    import_header_public_corrections(root, records, rows)
    import_header_public_corrections(root, records, rows, 'xinerama')
    import_header_public_corrections(root, records, rows, 'aprutil')
    import_header_public_corrections(root, records, rows, 'source177')
    import_codex_owner_corrections(root, records, rows)
    import_targeted_owner_correction(root, records, rows, 'DDTP-header-pending-correction-001',
        {'libfreexl-dev','libglib2.0-dev','libx11-xcb-dev','libxau-dev',
         'libxaw7-dev','libxdmcp-dev','libxxf86vm-dev','x11proto-dev'})
    import_signed_live_corrections(root,records,rows)
    import_signed_force_corrections(root,records,rows)
    import_websockets_owner_recovery(root,records,rows)
    import_reviewed_language_corrections(root,records,rows)
    import_targeted_owner_correction(root, records, rows,
        'DDTP-stronghold-owner-correction-003', {'python3-django-stronghold'})
    for stem, allowed in (
        ('DDTP-kimageannotator-correction-002', {'libkimageannotator-common'}),
        ('DDTP-nftables-owner-correction', {'libnftables1'}),
        ('DDTP-libdw-owner-correction', {'libdw-dev'}),
        ('DDTP-elementary-owner-correction-174', {'libelementary-data'}),
        ('DDTP-fyba-owner-correction', {'libfyba-dev'}),
        ('DDTP-assuan-owner-correction', {'libassuan-dev'}),
        ('DDTP-x11-owner-correction', {'libx11-dev'}),
        ('DDTP-sm-owner-correction', {'libsm-dev'}),
        ('DDTP-xrandr-owner-correction', {'libxrandr-dev'}),
        ('DDTP-xtst-owner-correction', {'libxtst-dev'}),
        ('DDTP-supertuxkart-owner-correction', {'supertuxkart'}),
        ('DDTP-ttkthemes-owner-correction', {'python3-ttkthemes'}),
        ('DDTP-gcc-threading-owner-correction',
         {'gcc-mingw-w64-i686-win32', 'gcc-mingw-w64-x86-64-posix'}),
    ):
        import_targeted_owner_correction(root, records, rows, stem, allowed)
    import_source_compared_owner_batches(root,records,rows)
    import_existing_owner_readbacks(root,records,rows)
    import_observed_readbacks(root,records,rows,'x11')
    import_observed_readbacks(root,records,rows,'aprutil')
    import_observed_readbacks(root,records,rows,'perl170')
    import_observed_readbacks(root,records,rows,'flagged175')
    import_codex_owner_corrections(root,records,rows)
    import_local_language_owner_saves(root,records,rows)
    import_reflow_owner_correction(root,records,rows)
    import_queue_owner_corrections(root,records,rows)
    from ddtp_observed_pending import observations
    for row, markers in observations(root):
        name = row['package']
        stamp = max(m['observed_at'] for m in markers)
        if stamp <= records.get(name, {}).get('timestamp', 0):
            continue
        records[name] = dict(status='pending_verified', owner='yeager',
                             description_id=row['description_id'], timestamp=stamp)
        rows[name] = row
    return records,rows


def import_local_language_owner_saves(root, records, rows):
    """Import hash-bound owner saves from the local language correction workflow."""
    for batch in sorted(root.glob('DDTP-lokal-språkrättning-[0-9][0-9][0-9].json')):
        journal=batch.with_name(batch.stem+'.submission.jsonl')
        report=batch.with_name(batch.stem+'-alla-granskningar.json')
        if not journal.exists() or not report.exists():
            continue
        raw=batch.read_bytes()
        qa=json.loads(report.read_text())
        if qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest():
            continue
        checks={q['package']:q for q in qa['rows']}
        receipts=[json.loads(line) for line in journal.read_text().splitlines() if line.strip()]
        valid=[]
        for receipt in receipts:
            name=receipt.get('package')
            old=rows.get(name)
            if (receipt.get('status')=='saved' and receipt.get('owner_before')=='yeager'
                and receipt.get('owner_after')=='yeager' and old
                and receipt.get('old_translation_sha256')==candidate_sha(old)):
                valid.append(receipt)
        proposals=[]
        for row in json.loads(raw):
            q=checks.get(row['package'],{})
            if (q.get('all_five_reports_current') and not q.get('lint_errors')
                and q.get('source_sha256')==row.get('source_sha256')
                and q.get('candidate_sha256')==candidate_sha(row)):
                proposals.append(dict(row,previous_sha256=next(
                    (r['old_translation_sha256'] for r in valid
                     if r['package']==row['package'] and r.get('candidate_sha256')==candidate_sha(row)),None)))
        merge_targeted(records,rows,proposals,valid)


def import_reflow_owner_correction(root, records, rows):
    """Import verified owner saves after checking equivalent English reflow."""
    from ddtp_queue_review_corrected import canon
    batches=(
        ('DDTP-libcogl-pango20-owner-correction-001','DDTP-libcogl-pango20-owner-apply-001.jsonl',{'libcogl-pango20'}),
        ('DDTP-kf5itemviews-owner-correction-001','DDTP-kf5itemviews-owner-correction-001.jsonl',
         {'libkf5itemviews5','libkf5itemviews-data'}),
        ('DDTP-liblzma5-owner-correction-016','DDTP-liblzma5-owner-correction-016.jsonl',
         {'liblzma5'}),
        ('DDTP-gvfs-owner-correction-019','DDTP-gvfs-owner-correction-019.jsonl',{'gvfs'}),
        ('DDTP-priority-owner-correction-020','DDTP-priority-owner-correction-020.jsonl',
         {'system-config-printer-common'}),
        ('DDTP-amdgpu-correction','DDTP-amdgpu-correction.jsonl',{'xserver-xorg-video-amdgpu'}),
        ('DDTP-powerdevil-correction','DDTP-powerdevil-correction.jsonl',{'powerdevil-data'}),
        ('DDTP-attr-correction','DDTP-attr-correction.jsonl',{'python3-attr'}),
        ('DDTP-bind9-pending-correction','DDTP-bind9-pending-correction.jsonl',{'bind9'}),
    )
    for stem,log,allowed in batches:
        batch=root/(stem+'.json'); journal=root/log
        report=batch.with_name(batch.stem+'-alla-granskningar.json')
        if not all(p.exists() for p in (batch,journal,report)):
            continue
        raw=batch.read_bytes()
        qa=json.loads(report.read_text())
        if qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest():
            continue
        checks={x['package']:x for x in qa['rows']}
        receipts=[json.loads(line) for line in journal.read_text().splitlines() if line.strip()]
        for row in json.loads(raw):
            name=row['package']; old=rows.get(name); prior=records.get(name,{})
            check=checks.get(name,{})
            if (name not in allowed or not old or not check.get('all_five_reports_current')
                or check.get('lint_errors') or check.get('source_sha256')!=row['source_sha256']
                or check.get('candidate_sha256')!=candidate_sha(row)
                or sha(row['original_short'],row['original_long'])!=row['source_sha256']
                or canon(old['original_short'])!=canon(row['original_short'])
                or canon(old['original_long'])!=canon(row['original_long'])):
                continue
            for receipt in receipts:
                if (receipt.get('package')==name and receipt.get('status')=='saved'
                    and receipt.get('account')=='yeager'
                    and receipt.get('owner_before')==receipt.get('owner_after')=='yeager'
                    and receipt.get('old_translation_sha256')==candidate_sha(old)
                    and receipt.get('source_sha256')==row['source_sha256']
                    and receipt.get('candidate_sha256')==candidate_sha(row)
                    and prior.get('description_id') is not None
                    and (row.get('description_id')==prior.get('description_id')
                         or (stem in ('DDTP-kf5itemviews-owner-correction-001','DDTP-amdgpu-correction',
                                      'DDTP-powerdevil-correction','DDTP-attr-correction',
                                      'DDTP-bind9-pending-correction')
                             and row.get('description_id') is None))
                    and receipt.get('timestamp',0)>prior.get('timestamp',0)):
                    records[name]=dict(receipt,status='saved_verified',description_id=prior['description_id'])
                    rows[name]=row
                    break


def import_zlib_observed_legacy(root,records,rows):
    """Recover a historical verified save only with fresh exact owner evidence."""
    batch=root/'DDTP-zlib-existing-pending-029.json'
    proof=root/'DDTP-zlib-owner-readback-469.json'
    log=root/'DDTP-zlib-force-submission.jsonl'
    report=batch.with_name(batch.stem+'-alla-granskningar.json')
    if not all(p.exists() for p in (batch,proof,log,report)): return
    raw=batch.read_bytes()
    qa=json.loads(report.read_text())
    observed=json.loads(proof.read_text())
    row=json.loads(raw)[0]
    name=row['package']
    if name!='zlib1g' or name in records: return
    q=next((x for x in qa['rows'] if x['package']==name),{})
    receipts=[json.loads(line) for line in log.read_text().splitlines() if line.strip()]
    receipt=next((x for x in reversed(receipts) if x.get('package')==name
        and x.get('status')=='saved_verified' and x.get('account')=='yeager'
        and x.get('source_sha256')==row.get('source_sha256')
        and x.get('candidate_sha256')==candidate_sha(row)),None)
    if (not receipt or qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest()
        or observed.get('batch_sha256')!=qa['batch_sha256']
        or observed.get('method')!='authenticated_exact_source_and_target_readback'
        or observed.get('owner')!='yeager' or observed.get('package')!=name
        or observed.get('description_id')!=receipt.get('description_id')
        or observed.get('save_receipt_timestamp')!=receipt.get('timestamp')
        or observed.get('observed_at',0)<receipt.get('timestamp',0)
        or sha(row['original_short'],row['original_long'])!=row.get('source_sha256')
        or observed.get('source_sha256')!=row.get('source_sha256')
        or observed.get('candidate_sha256')!=candidate_sha(row)
        or not q.get('all_five_reports_current') or q.get('lint_errors')
        or q.get('source_sha256')!=row.get('source_sha256')
        or q.get('candidate_sha256')!=candidate_sha(row)): return
    records[name]=dict(receipt,verification='existing_owner_live_readback')
    rows[name]=dict(row,description_id=receipt['description_id'])


def import_observed_readbacks(root, records, rows, kind):
    """Index observed text only with matching prior identity and current QA."""
    configurations={
        'flagged175': ('DDTP-flagged-existing-owner-readbacks-175.json',
                       ('libcrypt-urandom-perl','liblingua-preferred-perl','libtext-markdown-perl',
                        'libmath-random-isaac-xs-perl','libarray-utils-perl','libclass-load-xs-perl',
                        'libmoose-perl','libcyrus-imap-perl','liblocale-currency-format-perl'),
                       'existing_owner_live_readback'),
        'perl170': ('DDTP-perl-existing-owner-readbacks-170.json',
                    ('libclass-accessor-grouped-perl','libfile-next-perl',
                     'libclass-c3-componentised-perl','libtext-csv-xs-perl',
                     'libcontext-preserve-perl','libclass-accessor-chained-perl',
                     'libstream-buffered-perl','liblingua-en-inflect-perl'),
                    'existing_owner_live_readback'),
        'x11': ('DDTP-x11-existing-owner-readbacks-166.json',
                ('libx11-dev','libsm-dev','libxrandr-dev','libxtst-dev'),
                'existing_owner_live_readback'),
        'aprutil': ('DDTP-aprutil-existing-public-readback-167.json',
                    ('libaprutil1t64',),'existing_public_readback'),
    }
    filename,allowed,status=configurations[kind]
    batch=root/filename
    log=batch.with_suffix('.jsonl')
    report=batch.with_name(batch.stem+'-alla-granskningar.json')
    if not all(p.exists() for p in (batch,log,report)):
        return
    raw=batch.read_bytes()
    qa=json.loads(report.read_text())
    if qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest():
        return
    checks={r['package']:r for r in qa['rows']}
    receipts={r['package']:r for r in map(json.loads,log.read_text().splitlines())}
    for row in json.loads(raw):
        name=row['package']; old=rows.get(name); prior=records.get(name,{})
        receipt=receipts.get(name,{}); q=checks.get(name,{})
        if (name not in allowed or not old or receipt.get('status')!=status
            or (kind in ('x11','perl170','flagged175') and (receipt.get('account')!='yeager'
                                 or receipt.get('owner_after')!='yeager'))
            or (kind=='aprutil' and not receipt.get('url'))
            or not row.get('description_id')
            or row['description_id']!=prior.get('description_id')
            or receipt.get('description_id')!=row['description_id']
            or receipt.get('timestamp',0)<=prior.get('timestamp',0)
            or row.get('previous_sha256')!=candidate_sha(old)
            or receipt.get('previous_candidate_sha256')!=candidate_sha(old)
            or row.get('source_sha256')!=old.get('source_sha256')
            or sha(row['original_short'],row['original_long'])!=row.get('source_sha256')
            or receipt.get('source_sha256')!=row.get('source_sha256')
            or receipt.get('candidate_sha256')!=candidate_sha(row)
            or not q.get('all_five_reports_current') or q.get('lint_errors')
            or q.get('source_sha256')!=row.get('source_sha256')
            or q.get('candidate_sha256')!=candidate_sha(row)):
            continue
        records[name]=dict(receipt,status=('saved_verified' if kind in ('x11','perl170','flagged175') else 'public_verified'),
                           verification=status)
        rows[name]=row


def import_existing_owner_readbacks(root, records, rows):
    """Index verified live ownership without recording a new submission."""
    from ddtp_queue_review_corrected import canon
    batch=root/'DDTP-existing-owner-102.json'
    log=batch.with_suffix('.jsonl')
    report=batch.with_name(batch.stem+'-alla-granskningar.json')
    if not all(p.exists() for p in (batch,log,report)):
        return
    raw=batch.read_bytes()
    qa=json.loads(report.read_text())
    if qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest():
        return
    checks={r['package']:r for r in qa['rows']}
    receipts={r['package']:r for r in map(json.loads,log.read_text().splitlines())}
    for row in json.loads(raw):
        name=row['package']; receipt=receipts.get(name,{}); q=checks.get(name,{})
        if (receipt.get('status')!='existing_owner_live_readback'
            or receipt.get('owner_after')!='yeager' or receipt.get('account')!='yeager'
            or not row.get('description_id') or receipt.get('description_id')!=row['description_id']
            or receipt.get('source_sha256')!=row.get('source_sha256')
            or sha(row['original_short'],row['original_long'])!=row.get('source_sha256')
            or receipt.get('candidate_sha256')!=candidate_sha(row)
            or not q.get('all_five_reports_current') or q.get('lint_errors')
            or q.get('source_sha256')!=row['source_sha256']
            or q.get('candidate_sha256')!=candidate_sha(row)
            or receipt.get('timestamp',0)<=records.get(name,{}).get('timestamp',0)):
            continue
        inv=root/'.ddtp-signed-qa'/row['release_sha256']/row['signed_inventory']
        if not inv.exists() or hashlib.sha256(inv.read_bytes()).hexdigest()!=row['signed_inventory_sha256']:
            continue
        old=next((r for r in json.loads(inv.read_text()) if r['package']==name),{})
        if (old.get('source_sha256')!=row['source_sha256']
            or candidate_sha(old)!=row.get('signed_previous_sha256')):
            continue
        previous=rows.get(name)
        if previous and (canon(previous['original_short'])!=canon(row['original_short'])
                         or canon(previous['original_long'])!=canon(row['original_long'])
                         or records[name].get('description_id')!=row['description_id']):
            continue
        records[name]=dict(receipt,status='saved_verified',verification='existing_owner_live_readback')
        rows[name]=row



def import_source_compared_owner_batches(root,records,rows):
    # These batches have exact live owner readbacks. Preserve the existing
    # description ID only when the previous source and translation still match.
    for stem in ('DDTP-ecore-owner-correction-007',
                 'DDTP-language-owner-correction-008',
                 'DDTP-perl-owner-correction-010',
                 'DDTP-statistics-owner-correction-011',
                 'DDTP-ranked-owner-correction-014',
                 'DDTP-ranked-owner-correction-015'):
        batch=root/(stem+'.json')
        journal=batch.with_suffix('.jsonl')
        report=batch.with_name(stem+'-alla-granskningar.json')
        if not all(p.exists() for p in (batch,journal,report)): continue
        raw=batch.read_bytes()
        qa=json.loads(report.read_text())
        if qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest(): continue
        checks={q['package']:q for q in qa['rows']}
        preflight={
            'DDTP-ecore-owner-correction-007':'DDTP-ecore-preflight-005.json',
            'DDTP-language-owner-correction-008':'DDTP-language-preflight-006.json',
            'DDTP-perl-owner-correction-010':'DDTP-perl-preflight-009.json',
            'DDTP-statistics-owner-correction-011':'DDTP-statistics-preflight-011.json',
            'DDTP-ranked-owner-correction-014':'DDTP-ranked-preflight-014.json',
            'DDTP-ranked-owner-correction-015':'DDTP-ranked-preflight-015.json',
        }[stem]
        prepath=root/preflight
        if not prepath.exists(): continue
        observed={p['package']:p for p in json.loads(prepath.read_text())}
        receipts=[json.loads(line) for line in journal.read_text().splitlines() if line.strip()]
        for row in json.loads(raw):
            name=row['package']; old=rows.get(name); prior=records.get(name,{})
            q=checks.get(name,{})
            p=observed.get(name,{})
            if (not old or not prior.get('description_id')
                or p.get('owner')!='yeager' or p.get('source_matches') is not True
                or p.get('source_sha256')!=row.get('source_sha256')
                or p.get('previous_candidate_sha256')!=candidate_sha(old)
                or sha(p.get('live_short',''),p.get('live_long',''))!=row.get('translation_sha256')
                or not q.get('all_five_reports_current') or q.get('lint_errors')
                or q.get('source_sha256')!=row.get('source_sha256')
                or q.get('candidate_sha256')!=candidate_sha(row)
                or sha(row['original_short'],row['original_long'])!=row.get('source_sha256')
                or prior.get('source_sha256')!=row.get('source_sha256')
                or p.get('checked_at',0)<=prior.get('timestamp',0)):
                continue
            valid=[r for r in receipts if r.get('package')==name
                   and r.get('status')=='saved' and r.get('account')=='yeager'
                   and r.get('owner_before')=='yeager' and r.get('owner_after')=='yeager'
                   and r.get('source_sha256')==row['source_sha256']
                   and r.get('old_translation_sha256')==row['translation_sha256']
                   and r.get('candidate_sha256')==candidate_sha(row)
                   and r.get('timestamp',0)>prior.get('timestamp',0)]
            if valid:
                receipt=max(valid,key=lambda r:r['timestamp'])
                records[name]=dict(receipt,status='saved_verified',description_id=prior['description_id'])
                rows[name]=dict(row,description_id=prior['description_id'])


def import_header_public_corrections(root, records, rows, kind='header'):
    """Import only hash-bound header edits with a verified owner readback."""
    if kind not in ('header', 'xinerama', 'aprutil', 'source177'):
        raise ValueError('Unknown public correction family')
    batch = root/f'DDTP-{kind}-public-corrections.json'
    journal = root/f'DDTP-{kind}-public-submissions.jsonl'
    report = batch.with_name(batch.stem+'-alla-granskningar.json')
    evidence = root/f'DDTP-{kind}-public-correction-evidence.json'
    if not all(p.exists() for p in (batch, journal, report, evidence)):
        return
    raw = batch.read_bytes()
    qa = json.loads(report.read_text())
    if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
        return
    checks = {r['package']:r for r in qa['rows']}
    proofs = {r['package']:r for r in json.loads(evidence.read_text())}
    receipts = [json.loads(line) for line in journal.read_text().splitlines() if line.strip()]
    for row in json.loads(raw):
        name = row['package']
        q, proof = checks.get(name,{}), proofs.get(name,{})
        old, prior = rows.get(name), records.get(name,{})
        if (not old or not q.get('all_five_reports_current') or q.get('lint_errors')
            or q.get('source_sha256') != row.get('source_sha256')
            or q.get('candidate_sha256') != candidate_sha(row)
            or proof.get('method') != 'local_assistant_source_comparison'
            or not proof.get('note')
            or sha(row['original_short'],row['original_long']) != row.get('source_sha256')
            or proof.get('source_sha256') != row.get('source_sha256')
            or prior.get('source_sha256') != row.get('source_sha256')
            or proof.get('previous_candidate_sha256') != candidate_sha(old)
            or proof.get('candidate_sha256') != candidate_sha(row)):
            continue
        valid = [r for r in receipts if r.get('package') == name
                 and r.get('status') == 'saved_verified' and r.get('account') == 'yeager'
                 and r.get('source_sha256') == row['source_sha256']
                 and r.get('candidate_sha256') == candidate_sha(row)
                 and r.get('description_id') == prior.get('description_id')
                 and r.get('description_id')
                 and r.get('timestamp',0) > prior.get('timestamp',0)]
        if valid:
            receipt = max(valid,key=lambda r:r['timestamp'])
            records[name] = receipt
            rows[name] = dict(row,description_id=receipt['description_id'])


def import_targeted_owner_correction(root, records, rows, stem, allowed):
    """Include the verified owner edit only with its exact QA and prior revision."""
    batch = root / (stem + '.json')
    journal = batch.with_suffix('.jsonl')
    report = batch.with_name(batch.stem + '-alla-granskningar.json')
    if not all(p.exists() for p in (batch, journal, report)):
        return
    raw = batch.read_bytes()
    qa = json.loads(report.read_text())
    if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
        return
    checks = {r['package']: r for r in qa['rows']}
    proposals = []
    for row in json.loads(raw):
        check = checks.get(row['package'], {})
        if (row['package'] in allowed
                and check.get('all_five_reports_current') and not check.get('lint_errors')
                and check.get('source_sha256') == row.get('source_sha256')
                and check.get('candidate_sha256') == candidate_sha(row)):
            # Older owner corrections name the prior live hash
            # translation_sha256. Bind it to the same merge check.
            proposal = dict(row, previous_sha256=row.get(
                'previous_sha256', row.get('translation_sha256')))
            # This historical batch explicitly stored a null ID. The exact
            # prior source and translation and saved receipt still bind it.
            if stem == 'DDTP-targeted-live-sort-naturally' and proposal.get('description_id') is None:
                proposal.pop('description_id', None)
            proposals.append(proposal)
    receipts = [json.loads(line) for line in journal.read_text().splitlines() if line.strip()]
    merge_targeted(records, rows, proposals, receipts)


def import_reviewed_language_corrections(root, records, rows):
    """Follow exact owner-edit receipts from the language correction workflow."""
    for pattern in ('DDTP-batch473-fix-correction-*.jsonl',
                    'DDTP-batch473-node-correction-*.jsonl',
                    'DDTP-batch473-language-correction-*.jsonl',
                    'DDTP-older-language-correction-*.jsonl'):
        for log in sorted(root.glob(pattern)):
            if not re.fullmatch(r'DDTP-[a-z0-9-]+-correction-\d{3}\.jsonl', log.name):
                continue
            batch=log.with_suffix('.json')
            report=batch.with_name(batch.stem+'-alla-granskningar.json')
            if not batch.exists() or not report.exists(): continue
            raw=batch.read_bytes()
            qa=json.loads(report.read_text())
            if qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest(): continue
            checks={r['package']:r for r in qa['rows']}
            receipts=[json.loads(line) for line in log.read_text().splitlines() if line.strip()]
            proposals={r['package']:r for r in json.loads(raw)}
            for receipt in receipts:
                n=receipt.get('package'); r=proposals.get(n); q=checks.get(n,{})
                previous=rows.get(n); prior=records.get(n,{})
                if (not r or not previous or receipt.get('status')!='saved'
                    or receipt.get('account')!='yeager' or receipt.get('owner_after')!='yeager'
                    or not q.get('all_five_reports_current') or q.get('lint_errors')
                    or q.get('source_sha256')!=r.get('source_sha256')
                    or q.get('candidate_sha256')!=candidate_sha(r)
                    or receipt.get('source_sha256')!=r.get('source_sha256')
                    or receipt.get('candidate_sha256')!=candidate_sha(r)
                    or sha(r['original_short'],r['original_long'])!=r.get('source_sha256')
                    or prior.get('source_sha256')!=r.get('source_sha256')
                    or r.get('translation_sha256')!=candidate_sha(previous)
                    or receipt.get('old_translation_sha256')!=candidate_sha(previous)
                    or not prior.get('description_id')
                    or receipt.get('description_id')!=prior.get('description_id')
                    or receipt.get('timestamp',0)<=prior.get('timestamp',0)):
                    continue
                records[n]=dict(receipt,status='saved_verified')
                rows[n]=dict(r,description_id=prior['description_id'])


def import_queue_owner_corrections(root, records, rows):
    """Import exact, independently read-back owner edits from the queue worker."""
    journals = sorted(root.glob('DDTP-*-correction-*.corrections.jsonl'))
    special_pattern = r'DDTP-(?:existing-queue|live-language)-corrections-\d{3}'
    for family in ('existing-queue', 'live-language'):
        journals.extend(p for p in root.glob(f'DDTP-{family}-corrections-*.corrections.jsonl')
                        if re.fullmatch(special_pattern + r'\.corrections\.jsonl', p.name))
    for journal in journals:
        match = re.fullmatch(r'(DDTP-[a-z0-9-]+-correction-\d{3})\.corrections\.jsonl', journal.name)
        special = bool(re.fullmatch(special_pattern + r'\.corrections\.jsonl', journal.name))
        if not match and not special:
            continue
        batch = root / ((match.group(1) if match else journal.name.removesuffix('.corrections.jsonl')) + '.json')
        report = batch.with_name(batch.stem + '-alla-granskningar.json')
        if not batch.exists() or not report.exists():
            continue
        raw = batch.read_bytes()
        qa = json.loads(report.read_text())
        if qa.get('batch_sha256') != hashlib.sha256(raw).hexdigest():
            continue
        checks = {q['package']: q for q in qa['rows']}
        proposals = {r['package']: r for r in json.loads(raw)}
        receipts = [json.loads(line) for line in journal.read_text().splitlines() if line.strip()]
        for receipt in sorted(receipts, key=lambda r: r.get('timestamp', 0)):
            name = receipt.get('package')
            row, previous, prior = proposals.get(name), rows.get(name), records.get(name, {})
            q = checks.get(name, {})
            if (not row or not previous or receipt.get('status') != 'saved'
                or not receipt.get('readback_verified') or receipt.get('account') != 'yeager'
                or receipt.get('owner_after') != 'yeager' or not prior.get('description_id')
                or receipt.get('description_id') != prior['description_id']
                or not q.get('all_five_reports_current') or q.get('lint_errors')
                or q.get('source_sha256') != row.get('source_sha256')
                or q.get('candidate_sha256') != candidate_sha(row)
                or receipt.get('source_sha256') != row.get('source_sha256')
                or receipt.get('candidate_sha256') != candidate_sha(row)
                or sha(row['original_short'], row['original_long']) != row['source_sha256']
                or prior.get('source_sha256') != row['source_sha256']
                or row.get('translation_sha256', row.get('previous_sha256')) != candidate_sha(previous)
                or receipt.get('timestamp', 0) <= prior.get('timestamp', 0)):
                continue
            records[name] = dict(receipt, status='saved_verified')
            rows[name] = dict(row, description_id=prior['description_id'])


def review_quality_rows(root, rows):
    """Require hash-bound five-tool evidence and reject obvious untranslated prose."""
    from ddtp_surface_language import issues
    from ddtp_batch_paths import archive_batches
    paths=archive_batches(root)
    paths.extend(p for p in root.glob('DDTP-queue-owner-observed-*.json')
                 if re.fullmatch(r'DDTP-queue-owner-observed-[0-9]{3,}\.json', p.name))
    paths.extend(root.glob('DDTP-lokal-språkrättning-[0-9][0-9][0-9].json'))
    paths.append(root/'DDTP-libcogl-pango20-owner-correction-001.json')
    paths.append(root/'DDTP-kf5itemviews-owner-correction-001.json')
    paths.append(root/'DDTP-liblzma5-owner-correction-016.json')
    paths.append(root/'DDTP-gvfs-owner-correction-019.json')
    paths.append(root/'DDTP-priority-owner-correction-020.json')
    paths.append(root/'DDTP-amdgpu-correction.json')
    paths.extend(root/(s+'.json') for s in ('DDTP-powerdevil-correction','DDTP-attr-correction',
                                           'DDTP-bind9-pending-correction'))
    paths.append(root/'DDTP-zlib-existing-pending-029.json')
    paths.append(root/'DDTP-kimageannotator-correction-002.json')
    paths.append(root/'DDTP-targeted-live-held-network-001.json')
    paths.append(root/'DDTP-targeted-live-held-network-002.json')
    paths.append(root/'DDTP-targeted-live-intel-vaapi.json')
    paths.append(root/'DDTP-targeted-live-sort-naturally.json')
    paths.append(root/'DDTP-targeted-live-plasma-widgets.json')
    paths.append(root/'DDTP-targeted-live-desktop-list-fixes.json')
    paths.append(root/'DDTP-targeted-live-locker-kleo-data.json')
    paths.append(root/'DDTP-targeted-live-typing.json')
    paths.append(root/'DDTP-targeted-live-kf5config-data.json')
    paths.extend(p for p in root.glob('DDTP-signed-qa-fixes-???.json')
                 if re.fullmatch(r'DDTP-signed-qa-fixes-\d{3}\.json', p.name))
    paths.extend(root / name for name in ('DDTP-signed-notify-correction-001.json',
                 'DDTP-signed-terminology-correction-002.json',
                 'DDTP-signed-terminology-correction-003.json',
                 'DDTP-signed-paragraph-unique-001.json'))
    for family in ('existing-queue', 'live-language'):
        paths.extend(p for p in root.glob(f'DDTP-{family}-corrections-*.json')
                     if re.fullmatch(r'DDTP-(?:existing-queue|live-language)-corrections-\d{3}\.json', p.name))
    paths.extend(p for p in root.glob('DDTP-observed-pending-???.json')
                 if re.fullmatch(r'DDTP-observed-pending-\d{3}\.json', p.name))
    paths.extend(root/(stem+'.json') for stem in (
        'DDTP-nftables-owner-correction','DDTP-libdw-owner-correction','DDTP-elementary-owner-correction-174',
        'DDTP-fyba-owner-correction','DDTP-assuan-owner-correction',
        'DDTP-x11-owner-correction','DDTP-sm-owner-correction',
        'DDTP-xrandr-owner-correction','DDTP-xtst-owner-correction',
        'DDTP-ecore-owner-correction-007','DDTP-language-owner-correction-008',
        'DDTP-perl-owner-correction-010','DDTP-statistics-owner-correction-011',
        'DDTP-ranked-owner-correction-014','DDTP-ranked-owner-correction-015')
        if (root/(stem+'.json')).exists())
    for pattern in ('DDTP-source177-public-corrections.json', 'DDTP-flagged-existing-owner-readbacks-175.json', 'DDTP-perl-existing-owner-readbacks-170.json', 'DDTP-header-public-corrections.json', 'DDTP-xinerama-public-corrections.json', 'DDTP-aprutil-public-corrections.json', 'DDTP-x11-existing-owner-readbacks-166.json', 'DDTP-aprutil-existing-public-readback-167.json', 'DDTP-existing-owner-102.json', 'DDTP-targeted-live-priority-*.json', 'DDTP-signed-live-correction-*.json',
                    'DDTP-batch473-fix-correction-*.json', 'DDTP-batch473-node-correction-*.json',
                    'DDTP-batch473-language-correction-*.json', 'DDTP-older-language-correction-*.json'):
        paths.extend(p for p in root.glob(pattern) if '-alla-granskningar' not in p.name
                     and '-assessment' not in p.name and '-semantic' not in p.name
                     and '-l10n-lint' not in p.name and '-terminologi' not in p.name)
    # Verified owner corrections have their own batch and five-tool report.
    for journal in root.glob('DDTP-codex-*-submissions.jsonl'):
        batch=journal.with_name(journal.name.removesuffix('-submissions.jsonl')+'.json')
        if batch.exists(): paths.append(batch)
    for journal in root.glob('DDTP-*-correction-*.corrections.jsonl'):
        if re.fullmatch(r'DDTP-[a-z0-9-]+-correction-\d{3}\.corrections\.jsonl', journal.name):
            batch=journal.with_name(journal.name.removesuffix('.corrections.jsonl')+'.json')
            if batch.exists(): paths.append(batch)
    wanted={(n,r.get('source_sha256'),candidate_sha(r)) for n,r in rows.items()}
    verified=set()
    for batch in paths:
        report=batch.with_name(batch.stem+'-alla-granskningar.json')
        if not report.exists(): continue
        raw=batch.read_bytes()
        qa=json.loads(report.read_text())
        if qa.get('batch_sha256')!=hashlib.sha256(raw).hexdigest(): continue
        for q in qa.get('rows',[]):
            key=(q.get('package'),q.get('source_sha256'),q.get('candidate_sha256'))
            if key in wanted and q.get('all_five_reports_current') and not q.get('lint_errors'):
                verified.add(key)
    return {n:r for n,r in rows.items()
            if (n,r.get('source_sha256'),candidate_sha(r)) in verified and not issues(r)}
