<?php
error_reporting(E_ALL);
function add_action(...$a) {}
function do_action_ref_array(...$a) {}
function did_action(...$a) { return 1; }
function apply_filters($name,$value,...$args) { return $value; }
function untrailingslashit($p) { return rtrim($p,'/'); }
function trailingslashit($p) { return rtrim($p,'/').'/'; }
function wp_parse_url($u) { return parse_url($u); }
function content_url() { return 'https://example.test/wp-content'; }
function plugins_url() { return content_url().'/plugins'; }
function site_url() { return 'https://example.test'; }
function get_theme_root() { return '/var/www/wp-content/themes'; }
function determine_locale() { return $GLOBALS['test_locale']; }
define('WP_LANG_DIR',__DIR__.'/nonexistent-languages');
define('PB_PLUGIN_DIR',dirname(__DIR__,2).'/translated/');
foreach(['class-wp-dependency.php','class-wp-dependencies.php','class-wp-scripts.php','functions.wp-scripts.php','script-translation-functions.php'] as $f) require __DIR__.'/'.$f;
$results=[];
foreach(json_decode(file_get_contents(__DIR__.'/cases.json'),true) as $case) {
 $GLOBALS['wp_scripts']=new WP_Scripts();
 $GLOBALS['test_locale']='sv_SE';
 $handle=$case['handle'];
 wp_register_script($handle,plugins_url().'/pressbooks/'.$case['source'],[],null,true);
 // Execute the exact registration statement extracted from the changed plugin.
 eval($handle==='pb-a11y' ? 'wp_set_script_translations( \'pb-a11y\', \'pressbooks\', PB_PLUGIN_DIR . \'languages\' );' : 'wp_set_script_translations( \'color-picker\', \'pressbooks\', PB_PLUGIN_DIR . \'languages\' );');
 $obj=wp_scripts()->registered[$handle];
 if(!in_array('wp-i18n',$obj->deps,true)) throw new Exception('Missing dependency');
 // The test fixture uses the delivered JSON subdirectory instead of languages/.
 $obj->translations_path=dirname($case['file']);
 $js=wp_scripts()->print_translations($handle,false);
 if(!$js) throw new Exception('No translations loaded: '.$case['source']);
 $GLOBALS['test_locale']='en_US';
 if(wp_scripts()->print_translations($handle,false)!==false) throw new Exception('Wrong locale fallback');
 $results[]=['source'=>$case['source'],'javascript'=>$js];
}
echo json_encode($results);
