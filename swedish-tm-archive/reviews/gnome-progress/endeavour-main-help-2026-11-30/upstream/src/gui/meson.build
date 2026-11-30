subdir('assets')
subdir('gtk')

endeavour_incs += include_directories('.')

blueprints = custom_target(
  'blueprints',
  input: files(
    'gtd-new-task-list-dialog.blp',
    'gtd-sidebar-panel-row.blp',
    'gtd-sidebar-provider-group.blp',
    'gtd-sidebar.blp',
    'gtd-window.blp',
  ),
  output: '.',
  command: [
    find_program('blueprint-compiler'),
    'batch-compile',
    '@OUTPUT@',
    '@CURRENT_SOURCE_DIR@',
    '@INPUT@',
  ],
)

sources += gnome.compile_resources(
  'gui-resources',
  'gui.gresource.xml',
  c_name: 'gui',
  dependencies: blueprints
)

sources += files(
  'gtd-application.c',
  'gtd-color-button.c',
  'gtd-edit-pane.c',
  'gtd-markdown-renderer.c',
  'gtd-new-task-list-dialog.c',
  'gtd-new-task-row.c',
  'gtd-panel-all-tasks.c',
  'gtd-panel-inbox.c',
  'gtd-panel-next-week.c',
  'gtd-panel-task-list.c',
  'gtd-panel-today.c',
  'gtd-panel.c',
  'gtd-sidebar-list-row.c',
  'gtd-sidebar-panel-row.c',
  'gtd-sidebar-provider-group.c',
  'gtd-sidebar.c',
  'gtd-star-widget.c',
  'gtd-task-list-popover.c',
  'gtd-task-list-view.c',
  'gtd-task-row.c',
  'gtd-window.c'
)
