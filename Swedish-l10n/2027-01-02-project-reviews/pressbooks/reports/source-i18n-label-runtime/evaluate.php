<?php
$catalogue = json_decode(file_get_contents($argv[1]), true, 512, JSON_THROW_ON_ERROR);
function __($text, $domain) {
    global $catalogue;
    if ($domain !== 'pressbooks' || !isset($catalogue[$text])) throw new RuntimeException('Unexpected gettext lookup');
    return $catalogue[$text];
}
function _n($singular, $plural, $number, $domain) {
    if ($domain !== 'pressbooks') throw new RuntimeException('Unexpected plural domain');
    return $number === 1 ? $singular : $plural;
}
function admin_url($path) { return 'https://example.test/wp-admin/' . $path; }
$options = [
			'uppercase' => __( 'UPPERCASE', 'pressbooks' ),
			'titlecase' => __( 'Title Case', 'pressbooks' ),
			'label_for' => 'text_transform',
		];
$link = sprintf(
						'<a href="%s">%s</a>',
						admin_url( 'options-general.php?page=pressbooks_export_options' ),
						__( 'unlock your theme', 'pressbooks' )
					);
$messages = []; foreach ([1, 2] as $successfully_queued_count) { $messages[] = sprintf(_n( '%d export job queued.', '%d export jobs queued.', $successfully_queued_count, 'pressbooks' ), $successfully_queued_count); }
echo json_encode(['options' => $options, 'link' => $link, 'queue' => $messages], JSON_THROW_ON_ERROR);
