"""Fair, bounded selection for public DDTP verification."""
from ddtp_content_scope import requires_scope_review
from ddtp_verify_public import candidate_hash, check_due
from datetime import datetime


def review_times(submissions, reviews):
    """Latest recorded review per exact submitted revision."""
    saved = {(r.get('package'), r.get('source_sha256'), r.get('candidate_sha256')):
             r.get('description_id') for r in submissions if r.get('status') == 'saved_verified'}
    result = {}
    for r in reviews:
        identity = (r.get('package'), r.get('source_sha256'), r.get('candidate_sha256'))
        desc_id = saved.get(identity)
        before, after = r.get('review_count_before'), r.get('review_count_after')
        advanced = isinstance(before, int) and isinstance(after, int) and after > before
        if (not desc_id or r.get('status') not in ('reviewed', 'published')
                or not (advanced or r.get('status') == 'published')
                or not isinstance(r.get('timestamp'), (int, float))
                or (r.get('description_id') and r['description_id'] != desc_id)):
            continue
        key = (identity[0], desc_id, identity[2])
        result[key] = max(result.get(key, 0), r['timestamp'])
    return result


def needs_post_review_check(previous, reviewed_at):
    if not previous or not reviewed_at:
        return False
    try:
        return datetime.fromisoformat(previous['timestamp_utc']).timestamp() < reviewed_at
    except (ValueError, KeyError, TypeError):
        return True


def publication_times(submissions, reviews):
    """Prioritize readbacks after the final account published this exact revision."""
    saved = {(r.get('package'), r.get('source_sha256'), r.get('candidate_sha256')):
             r.get('description_id') for r in submissions if r.get('status') == 'saved_verified'}
    result = {}
    for r in reviews:
        identity = (r.get('package'), r.get('source_sha256'), r.get('candidate_sha256'))
        desc = saved.get(identity)
        stamp = r.get('timestamp')
        if (desc and r.get('description_id') == desc and r.get('account') == 'alma'
                and r.get('owner') == 'yeager' and r.get('status') == 'published'
                and r.get('review_count_before') == 2 and isinstance(stamp, (int, float))):
            key = (identity[0], desc, identity[2])
            result[key] = max(result.get(key, 0), stamp)
    return result


def select_window(entries, checks, now, limit=25, reviewed_at=None, published_at=None,
                  complete_at=None):
    new=[]
    retry=[]
    recheck=[]
    for row in entries:
        if requires_scope_review(row.get('original_short'),row.get('original_long')):
            continue
        key=(row['package'],row.get('description_id'),candidate_hash(row))
        previous=checks.get(key)
        # A previously verified public page must be read back again after the
        # final ordered account receipt. Earlier per-account review journals
        # may be incomplete while the full chain is already verified.
        latest_review=max((reviewed_at or {}).get(key,0), (complete_at or {}).get(key,0))
        if needs_post_review_check(previous, latest_review):
            recheck.append((previous.get('timestamp_utc',''),row))
            continue
        if not check_due(previous,now):
            continue
        if previous is None:
            new.append(row)
        else:
            retry.append((previous.get('timestamp_utc',''),row))
    rank=lambda r:(r.get('popcon_rank') if r.get('popcon_rank') is not None else 2147483647,r['package'])
    def publication_priority(row):
        key = (row['package'], row.get('description_id'), candidate_hash(row))
        complete = (complete_at or {}).get(key)
        if complete is not None:
            return (0, complete)
        stamp = (published_at or {}).get(key)
        return (1, stamp) if stamp is not None else (2, 0)
    new.sort(key=lambda row:(publication_priority(row), rank(row)))
    retry.sort(key=lambda pair:(publication_priority(pair[1]),pair[0],rank(pair[1])))
    recheck.sort(key=lambda pair:(publication_priority(pair[1]),pair[0],rank(pair[1])))
    # Reserve most of the window for fully ordered chains, across all three
    # queues. Keep some capacity for new submissions and older retries.
    all_due = new + [row for _, row in retry] + [row for _, row in recheck]
    complete = sorted((row for row in all_due if publication_priority(row)[0] == 0),
                      key=lambda row: (publication_priority(row), rank(row)))
    preferred = complete[:min(limit, max(1, limit * 4 // 5))]
    selected_ids = {id(row) for row in preferred}
    new = [row for row in new if id(row) not in selected_ids]
    retry = [(stamp, row) for stamp, row in retry if id(row) not in selected_ids]
    recheck = [(stamp, row) for stamp, row in recheck if id(row) not in selected_ids]
    budget = limit - len(preferred)
    if not budget:
        return preferred
    # Reserve room for post-review checks even under a constant stream of
    # new submissions. Unused slots remain available to the other queues.
    reserved=[row for _,row in recheck[:max(1,budget//2)]]
    remaining=budget-len(reserved)
    # Reserve slots for older pending checks when new submissions are plentiful.
    fresh=new[:min(remaining,max(1,remaining*3//5))]
    old=[row for _,row in retry[:remaining-len(fresh)]]
    if len(fresh)+len(old)<remaining:
        fresh=new[:remaining-len(old)]
    result=reserved+fresh+old
    if len(result)<budget:
        result.extend(row for _,row in recheck[len(reserved):budget-len(result)+len(reserved)])
    return preferred+result
