"""Check preservation of explicit list structure in DDTP descriptions."""
import re
from ddtp_locale_inventory import locale_list_issue

SEPARATOR = re.compile(r'\n[ \t]*\.[ \t]*\n')
MARKER = re.compile(r'^[ \t]+[-*+#] +\S', re.MULTILINE)
COMMAND_NAMES = ('ps', 'top', 'iotop', 'lsof', 'netstat', 'ifconfig', 'free')
TOOL_LIST = re.compile(
    r'\b(?:tools|commands|utilities|programs)\s+'
    r'([a-z][a-z0-9.+-]{1,19}(?:\s*,\s*(?:(?:and|or)\s+)?[a-z][a-z0-9.+-]{1,19}){2,})'
    r'(?=\s*[.;:]|\s*\n)', re.I)

def literal_tool_list_issues(source, translation):
    """Check literal names in explicitly enumerated source tool lists."""
    issues = []
    for index, (en, sv) in enumerate(zip(SEPARATOR.split(source), SEPARATOR.split(translation))):
        for match in TOOL_LIST.finditer(en):
            names = [re.sub(r'^(?:and|or)\s+', '', part.strip(), flags=re.I)
                     for part in match.group(1).split(',')]
            missing = [name for name in names
                       if not re.search(r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', sv)]
            if missing:
                issues.append(dict(kind='literal_tool_list', paragraph=index, missing=missing))
    return issues

def command_name_issues(source, translation):
    """Preserve literal command names in an explicitly named command list."""
    issues = []
    for index, (en, sv) in enumerate(zip(SEPARATOR.split(source), SEPARATOR.split(translation))):
        if not re.search(r'command[ -]line (?:tools|utilities|commands)', en, re.I):
            continue
        present = [name for name in COMMAND_NAMES
                   if re.search(r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', en)]
        if len(present) < 2:
            continue
        missing = [name for name in present
                   if not re.search(r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', sv)]
        if missing:
            issues.append(dict(kind='command_names', paragraph=index, missing=missing))
    return issues


def source_list_markers(text):
    """Exclude the known wrapped TagLib sentence misformatted as a list item."""
    matches=list(MARKER.finditer(text))
    return [m for m in matches if not (
        re.match(r'[ \t]+- current formats as a library user\.', text[m.start():])
        and re.search(r'or extend\s*\Z', text[:m.start()]))]


# Debian architecture identifiers are literal names, including in translations.
ARCHITECTURES = re.compile(
    r'(?<![A-Za-z0-9_])(?:amd64|i386|arm64|armel|armhf|ppc64el|ppc64|powerpc|'
    r's390x|riscv64|loong64|mips64el|mipsel|hurd-amd64|hurd-i386|'
    r'kfreebsd-amd64|kfreebsd-i386|sparc64|alpha|hppa|x32)(?![A-Za-z0-9_])', re.I)

def architecture_issues(source, translation):
    """Flag changed literal architecture identifiers for a source comparison."""
    # Alpha in an image's alpha channel is a color component, not a CPU.
    mask = lambda text: re.sub(r'\balpha(?=\s+(?:channel|losslessly)\b)', '', text, flags=re.I)
    original = {m.group().lower() for m in ARCHITECTURES.finditer(mask(source))}
    target = {m.group().lower() for m in ARCHITECTURES.finditer(mask(translation))}
    if original != target:
        return [dict(kind='architecture_identifiers', missing=sorted(original-target),
                     added=sorted(target-original))]
    return []


def structure_issues(source, translation):
    en, sv = SEPARATOR.split(source.strip('\r\n')), SEPARATOR.split(translation.strip('\r\n'))
    issues = architecture_issues(source, translation)
    issues.extend(command_name_issues(source, translation))
    issues.extend(literal_tool_list_issues(source, translation))
    locale_issue = locale_list_issue(source, translation)
    if locale_issue:
        issues.append(locale_issue)
    if len(en) != len(sv):
        issues.append(dict(kind='paragraph_count', source=len(en), target=len(sv)))
    for index, (original, translated) in enumerate(zip(en, sv)):
        count = len(source_list_markers(original))
        # The first description line can begin with a list marker before
        # Debian's continuation indentation is restored.
        if re.match(r'^[-*+#] +\S', original):
            count += 1
        target_count = len(MARKER.findall(translated))
        if count and count != target_count:
            issues.append(dict(kind='list_markers', paragraph=index,
                               source=count, target=target_count))
    return issues
