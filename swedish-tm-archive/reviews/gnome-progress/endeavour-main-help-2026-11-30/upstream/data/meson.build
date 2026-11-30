subdir('icons')

###########
# Desktop #
###########

desktop_conf = configuration_data()
desktop_conf.set('icon', application_id)
desktop = i18n.merge_file(
  type: 'desktop',
  input: configure_file(
    input: 'org.gnome.Todo.desktop.in.in',
    output: 'org.gnome.Todo.desktop.in',
    configuration: desktop_conf
  ),
  output: '@0@.desktop'.format(application_id),
  po_dir: po_dir,
  install: true,
  install_dir: endeavour_datadir / 'applications'
)

####################
# GSettings Schema #
####################

schema_conf = configuration_data()
schema_conf.set('GETTEXT_PACKAGE', meson.project_name())

schema_name = 'org.gnome.todo.gschema.xml'

schema = configure_file(
  input: schema_name + '.in',
  output: schema_name,
  install: true,
  install_dir: endeavour_schemadir,
  configuration: schema_conf
)

install_data(
  schema,
  install_dir: endeavour_schemadir
)

gnome.compile_schemas(
  depend_files: schema
)

#########
# D-Bus #
#########

service_conf = configuration_data()
service_conf.set('bindir', endeavour_bindir)
service_conf.set('application_id', application_id)

service = configure_file(
  input: 'org.gnome.Todo.service.in',
  output: '@0@.service'.format(application_id),
  install: true,
  install_dir: endeavour_datadir / 'dbus-1' / 'services',
  configuration: service_conf
)
