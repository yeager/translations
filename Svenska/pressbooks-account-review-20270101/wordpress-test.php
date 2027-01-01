<?php
$runtime = $argv[1];
require $runtime . '/plural-forms.php';
require $runtime . '/class-wp-translation-file.php';
require $runtime . '/class-wp-translation-file-mo.php';
require $runtime . '/class-wp-translation-controller.php';
$controller = WP_Translation_Controller::get_instance();
$controller->set_locale('sv_SE');
if (!$controller->load_file($argv[2], 'pressbooks')) throw new Exception('MO load failed');
$entries = json_decode(file_get_contents($argv[3]), true, flags: JSON_THROW_ON_ERROR);
$checks = 0;
foreach ($entries as $e) {
    $context = $e['context'] ?? '';
    if ($e['plural'] !== '') {
        foreach ([0, 1, 2] as $n) {
            $actual = $controller->translate_plural([$e['source'], $e['plural']], $n, $context, 'pressbooks');
            if ($actual !== $e['forms'][$n === 1 ? 0 : 1]) throw new Exception('Plural: ' . $e['source']);
            $checks++;
        }
    } else {
        $actual = $controller->translate($e['source'], $context, 'pressbooks');
        if ($actual !== $e['target']) throw new Exception('Lookup: ' . $e['source']);
        $checks++;
    }
}
echo "WordPress translation controller: $checks checks passed\n";
