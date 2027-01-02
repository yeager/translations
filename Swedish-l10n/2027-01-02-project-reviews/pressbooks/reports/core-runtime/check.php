<?php
namespace Pressbooks {
 class Book { public static $book = true; public static function isBook() { return self::$book; } }
}
namespace Pressbooks\L10n {
 function apply_filters($name, $value, $domain) { return $value; }
 function get_locale() { return 'sv_SE'; }
 function get_translations_for_domain($domain) { return new class { function translate($s) { return $s; } }; }
}
namespace {
 define('PB_PLUGIN_DIR', $argv[1] . '/');
 \Pressbooks\Book::$book = $argv[2] === 'book';
 require $argv[3];
 $expected = json_decode(file_get_contents($argv[4]), true, 512, JSON_THROW_ON_ERROR);
 if (!\Pressbooks\Book::$book) $expected = array_slice($expected, 0, 2, true);
 $actual = \Pressbooks\L10n\include_core_overrides();
 if ($actual !== $expected) throw new \RuntimeException('Native override array mismatch');
 foreach ($expected as $source => $target) {
  if (\Pressbooks\L10n\override_core_strings('WORDPRESS_FALLBACK', $source, 'default') !== $target)
   throw new \RuntimeException('Actual gettext filter mismatch: ' . $source);
 }
 if (\Pressbooks\L10n\override_core_strings('WORDPRESS_FALLBACK', 'AN_UNRELATED_STRING', 'default') !== 'WORDPRESS_FALLBACK')
  throw new \RuntimeException('Unexpected override of unrelated string');
 if (!\Pressbooks\Book::$book && \Pressbooks\L10n\override_core_strings('WORDPRESS_FALLBACK', 'Edit Site', 'default') !== 'WORDPRESS_FALLBACK')
  throw new \RuntimeException('Book-only override leaked into network context');
 echo json_encode(['scope' => $argv[2], 'native_entries' => count($actual), 'actual_gettext_filter_exact' => true], JSON_UNESCAPED_UNICODE), "\n";
}
