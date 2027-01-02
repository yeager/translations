"""Verify an exact English source against current signed Debian indexes."""
import hashlib
from ddtp_queue_review_corrected import canon

def verify_current_signed_source(row):
    from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
    verify_indexes()
    for path in (INDEX / 'Translation-en.xz', INDEX / 'Translation-contrib-en.xz'):
        for md5, package, lines in descriptions(path):
            if package != row['package'] or md5 != row['description_md5'] or not lines:
                continue
            short = lines[0].removeprefix('Description-en: ').removeprefix('Description: ')
            long = '\n'.join(lines[1:])
            if (hashlib.md5((short + '\n' + long + '\n').encode()).hexdigest() == md5
                and canon(short) == canon(row['original_short'])
                and canon(long) == canon(row['original_long'])):
                return
    raise ValueError('Source no longer in current signed Debian index')


