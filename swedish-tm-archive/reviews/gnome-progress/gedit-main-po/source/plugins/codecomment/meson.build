shared_module(
  'codecomment',
  sources: files(
    'gedit-code-comment-app-activatable.c',
    'gedit-code-comment-plugin.c',
    'gedit-code-comment-view-activatable.c',
    'gedit-code-comment-window-activatable.c',
  ),
  include_directories: root_include_dir,
  dependencies: libgedit_dep,
  install: true,
  install_dir: get_option('libdir') / 'gedit/plugins',
)

custom_target(
  'codecomment.plugin',
  input: 'codecomment.plugin.desktop.in',
  output: 'codecomment.plugin',
  command: msgfmt_plugin_cmd,
  install: true,
  install_dir: get_option('libdir') / 'gedit/plugins',
)
