shared_module(
  'drawspaces',
  sources: files(
    'gedit-drawspaces-app-activatable.c',
    'gedit-drawspaces-view-activatable.c',
  ),
  include_directories: root_include_dir,
  dependencies: libgedit_dep,
  install: true,
  install_dir: get_option('libdir') / 'gedit/plugins',
)

plugin_drawspaces_gschema_file = files('org.gnome.gedit.plugins.drawspaces.gschema.xml')
install_data(
  plugin_drawspaces_gschema_file,
  install_dir: get_option('datadir') / 'glib-2.0/schemas',
)

if xmllint.found()
  test(
    'validate-drawspaces-gschema',
    xmllint,
    args: [
      '--noout',
      '--dtdvalid', gschema_dtd,
      plugin_drawspaces_gschema_file,
    ]
  )
endif

drawspaces_plugin = custom_target(
  'drawspaces.plugin',
  input: 'drawspaces.plugin.desktop.in',
  output: 'drawspaces.plugin',
  command: msgfmt_plugin_cmd,
  install: true,
  install_dir: get_option('libdir') / 'gedit/plugins',
)
