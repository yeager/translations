<?php
$catalogue = json_decode(file_get_contents($argv[1]), true, 512, JSON_THROW_ON_ERROR);
function __($text, $domain) {
    global $catalogue;
    if ($domain !== 'pressbooks' || !array_key_exists($text, $catalogue)) {
        throw new RuntimeException('Unexpected gettext lookup');
    }
    return $catalogue[$text];
}
function wp_json_encode($value) { return json_encode($value, JSON_THROW_ON_ERROR); }
class _WP_Editors { public static $mce_locale = 'sv'; }
require $argv[2];
echo $strings;
