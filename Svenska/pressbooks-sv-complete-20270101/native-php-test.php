<?php
if (!setlocale(LC_ALL, 'sv_SE.UTF-8')) { throw new Exception('Swedish locale unavailable'); }
bindtextdomain('pressbooks', $argv[1]);
bind_textdomain_codeset('pressbooks', 'UTF-8');
$entries = json_decode(file_get_contents($argv[1] . '/fixtures.json'), true, flags: JSON_THROW_ON_ERROR);
$checks = 0;
foreach ($entries as $entry) {
    $source = $entry['context'] === null ? $entry['source'] : $entry['context'] . "\004" . $entry['source'];
    if ($entry['plural'] !== '') {
        foreach ([0, 1, 2] as $n) {
            $actual = dngettext('pressbooks', $source, $entry['plural'], $n);
            $expected = $entry['forms'][$n === 1 ? 0 : 1];
            if ($actual !== $expected) { throw new Exception('Plural mismatch: ' . $entry['source']); }
            $checks++;
        }
    } else {
        $actual = dgettext('pressbooks', $source);
        if ($actual !== $entry['target']) { throw new Exception('Lookup mismatch: ' . $entry['source']); }
        $checks++;
    }
}
foreach ([
    ['%1$s ID #%2$d: %3$s', ['Kapitel', 42, 'Text'], 'Kapitel ID #42: Text'],
    ['The disk is almost full (%d%% used).', [95], 'Disken är nästan full (95% används).'],
] as [$source, $args, $expected]) {
    $actual = sprintf(dgettext('pressbooks', $source), ...$args);
    if ($actual !== $expected) { throw new Exception('Formatting mismatch: ' . $source . ' => ' . $actual); }
    $checks++;
}
foreach ([1 => '1 exportjobb har lagts i kön.', 2 => '2 exportjobb har bearbetats.'] as $n => $expected) {
    $message = dngettext('pressbooks', '%d export job queued.', '%d export jobs processed.', $n);
    if (sprintf($message, $n) !== $expected) { throw new Exception('Export plural mismatch'); }
    $checks++;
}
echo "PHP " . PHP_VERSION . ": $checks native gettext and sprintf checks passed\n";
