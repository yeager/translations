plugin_wordcompletion_sources = files(
  'gedit-word-completion-plugin.c',
)

plugin_wordcompletion_gresources = gnome.compile_resources(
  'gedit-word-completion-resources',
  'gedit-word-completion.gresource.xml',
)

plugin_wordcompletion_sources += plugin_wordcompletion_gresources[0]

shared_module(
  'wordcompletion',
  sources: plugin_wordcompletion_sources,
  include_directories: root_include_dir,
  dependencies: libgedit_dep,
  install: true,
  install_dir: get_option('libdir') / 'gedit/plugins',
)

plugin_wordcompletion_gschema_file = files('org.gnome.gedit.plugins.wordcompletion.gschema.xml')
install_data(
  plugin_wordcompletion_gschema_file,
  install_dir: get_option('datadir') / 'glib-2.0/schemas',
)

if xmllint.found()
  test(
    'validate-wordcompletion-gschema',
    xmllint,
    args: [
      '--noout',
      '--dtdvalid', gschema_dtd,
      plugin_wordcompletion_gschema_file,
    ]
  )
endif

custom_target(
  'wordcompletion.plugin',
  input: 'wordcompletion.plugin.desktop.in',
  output: 'wordcompletion.plugin',
  command: msgfmt_plugin_cmd,
  install: true,
  install_dir: get_option('libdir') / 'gedit/plugins',
)
