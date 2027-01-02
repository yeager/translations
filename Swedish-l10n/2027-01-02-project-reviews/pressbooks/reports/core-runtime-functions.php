<?php
namespace Pressbooks\L10n;
function override_core_strings( $translated, $original, $domain ) {
	if ( $original === 'put your unique phrase here' ) {
		return $original;
	}

	$overrides = include_core_overrides();

	if ( isset( $overrides[ $original ] ) ) {
		$translations = get_translations_for_domain( $domain );
		$translated = $translations->translate( $overrides[ $original ] ); // @codingStandardsIgnoreLine
	}

	return $translated;
}

function include_core_overrides() {

	// Cheap cache
	static $_overrides = [];

	$locale = apply_filters( 'plugin_locale', get_locale(), 'pressbooks' );
	$filename = 'core-' . strtolower( str_replace( '_', '-', $locale ) ) . '.php';
	$filepath = PB_PLUGIN_DIR . 'languages/' . $filename;

	if ( ! isset( $_overrides[ $locale ] ) ) {
		$_overrides[ $locale ] = [];
		if ( file_exists( $filepath ) ) {
			$_overrides[ $locale ] = include $filepath;
		}
	}

	return $_overrides[ $locale ];
}
