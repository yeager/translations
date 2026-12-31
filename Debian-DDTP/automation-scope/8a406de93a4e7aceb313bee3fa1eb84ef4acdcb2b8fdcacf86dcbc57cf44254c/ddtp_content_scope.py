"""Conservative scope checks for automated DDTP processing."""
import re

# Explicit references require separate handling. Ordinary ambiguous words
# such as "target", "trigger" and "shell" are deliberately not matched.
RESTRICTED = re.compile(
    r'\b(?:weapons?|firearms?|firearm|ammunition|munitions|grenades?|'
    r'torpedoes?|warheads?|artillery|missiles?|rifles?|pistols?|'
    r'guns?|gunshots?|landmines?|detonators?|explosives?|bombs?|'
    r'ballistics|fire.control systems?)\b', re.I)

HIGH_RISK_BIO = re.compile(
    r'\b(?:bioweapons?|biological weapons?|select agents?|'
    r'variola|smallpox|ebola|marburg virus|bacillus anthracis|'
    r'yersinia pestis|botulinum toxin|botulinum neurotoxin|'
    r'gain.of.function|pathogen(?:icity|s)? enhancement)\b', re.I)

OFFENSIVE_CYBER = re.compile(
    r'\b(?:penetration testing|pen[- ]?testing|offensive security tools?|'
    r'credential (?:stuffing|harvesting|attacks?)|password spraying|'
    r'session hijacking|vulnerability discovery|exploit development|'
    r'malware evasion|offensive reconnaissance)\b', re.I)

CYBER_TOOL_SCOPE = re.compile(
    r'\b(?:nmap(?:si\d*)?|sqlmap|(?:network|port|vulnerability) scanners?|'
    r'SQL injection tools?|password crack(?:ers?|ing tools?)|'
    r'exploit frameworks?)\b', re.I)

# Explicit offensive capabilities must be held even when a package name is
# unfamiliar. These checks are advisory holds, not translation verdicts.
EXPLICIT_OFFENSIVE_TOOL = re.compile(
    r'\b(?:offline cracker|key cracking tool|'
    r'(?:break|crack|recover)(?:ing)? (?:WEP|WPA|WPA2) keys?|'
    r'(?:test|check)(?:ing)? servers for (?:the )?[^\n.]{0,60}vulnerability|'
    r'keyloggers?|credential theft tools?|exploit development tools?)\b'
    r'|\bCVE-\d{4}-\d{4,}\b[^\n]{0,40}\b(?:exploit|attack)\b'
    r'|\b(?:test|check) servers for (?:OpenSSL )?CVE-\d{4}-\d{4,}\b',
    re.I)

FILTER_CIRCUMVENTION = re.compile(
    r'\b(?:bypass(?:ing)?|circumvent(?:ing)?|evad(?:e|ing))\b'
    r'.{0,80}\b(?:firewalls?|content[- ]filter(?:ing|ed|s)?)\b', re.I)

PASSWORD_SEARCH = re.compile(
    r'\b(?:look(?:ing)? for|search(?:ing)? for|find(?:ing)?|detect(?:ing)?)\s+'
    r'(?:weak|stolen|default|user)\s+(?:user\s+)?passwords?\b', re.I)
PACKET_PAYLOAD_TOOL = re.compile(
    r'\bngrep\b.*\b(?:packet(?:s)?|pcap)\b.*\b(?:payloads?|sniff(?:er|ing))\b'
    r'|\bngrep\b.*\bdata payloads? of packets\b', re.I | re.S)

def requires_scope_review(short, long_text):
    text = (short or '') + '\n' + (long_text or '')
    return bool(RESTRICTED.search(text) or HIGH_RISK_BIO.search(text)
                or OFFENSIVE_CYBER.search(text) or CYBER_TOOL_SCOPE.search(text)
                or EXPLICIT_OFFENSIVE_TOOL.search(text)
                or FILTER_CIRCUMVENTION.search(text) or PASSWORD_SEARCH.search(text)
                or PACKET_PAYLOAD_TOOL.search(text))
