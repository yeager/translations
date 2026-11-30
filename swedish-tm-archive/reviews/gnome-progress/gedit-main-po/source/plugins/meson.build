msgfmt_plugin_cmd = [
  find_program('msgfmt'),
  '--desktop',
  '--keyword=Name',
  '--keyword=Description',
  '--template=@INPUT@',
  '-d', join_paths(srcdir, 'po'),
  '--output=@OUTPUT@'
]

subdir('bookmarks')
subdir('codecomment')
subdir('docinfo')
subdir('drawspaces')
subdir('filebrowser')
subdir('modelines')
subdir('quickhighlight')
subdir('smartspaces')
subdir('sort')
subdir('spell')
subdir('textsize')
subdir('time')
subdir('wordcompletion')
