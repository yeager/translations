shared_module(
  'smartspaces',
  sources: files(
    'gedit-smart-spaces-view-activatable.c',
  ),
  dependencies: libgedit_dep,
  include_directories: root_include_dir,
  install: true,
  install_dir: get_option('libdir') / 'gedit/plugins',
)

custom_target(
  'smartspaces.plugin',
  input: 'smartspaces.plugin.desktop.in',
  output: 'smartspaces.plugin',
  command: msgfmt_plugin_cmd,
  install: true,
  install_dir: get_option('libdir') / 'gedit/plugins',
)
