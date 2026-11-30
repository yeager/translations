plugin_bookmarks_sources = files(
  'gedit-bookmarks-app-activatable.c',
  'gedit-bookmarks-plugin.c',
)

subdir('messages')

shared_module(
  'bookmarks',
  sources: plugin_bookmarks_sources,
  include_directories: root_include_dir,
  dependencies: libgedit_dep,
  install: true,
  install_dir: get_option('libdir') / 'gedit/plugins',
)

custom_target(
  'bookmarks.plugin',
  input: 'bookmarks.plugin.desktop.in',
  output: 'bookmarks.plugin',
  command: msgfmt_plugin_cmd,
  install: true,
  install_dir: get_option('libdir') / 'gedit/plugins',
)
