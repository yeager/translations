###########
# Appdata #
###########

appdata_conf = configuration_data()
appdata_conf.set('appid', application_id)
appdata = i18n.merge_file(
  type: 'xml',
  input: configure_file(
    input: 'org.gnome.Todo.appdata.xml.in.in',
    output: 'org.gnome.Todo.appdata.xml.in',
    configuration: appdata_conf
  ),
  output: '@0@.appdata.xml'.format(application_id),
  po_dir: po_dir,
  install: true,
  install_dir: endeavour_datadir / 'metainfo'
)

# Validate Appdata
appstreamcli = find_program('appstreamcli', required: false)
if appstreamcli.found()
  test(
    'Validate appstream file',
    appstreamcli,
    args: ['validate', '--no-net', '--explain', appdata.full_path()],
    depends: appdata,
  )
endif

#############
# GResource #
#############

gresource = configure_file(
  input: 'appdata.gresource.xml.in',
  output: 'appdata.gresource.xml',
  configuration: appdata_conf,
)

sources += gnome.compile_resources(
  'appdata-resources',
  gresource,
  c_name: 'appdata',
  dependencies: [gresource, appdata],
)
