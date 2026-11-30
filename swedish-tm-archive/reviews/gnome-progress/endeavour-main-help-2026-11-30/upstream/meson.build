project(
     'endeavour',
              'c',
              # FIXME: Version Scheme?
          version: '45.alpha',
          license: 'GPL3+',
  default_options: [ 'buildtype=debugoptimized', 'warning_level=1' ],
    meson_version: '>= 0.58.0'
)

###########
# Version #
###########

endeavour_version = meson.project_version()
version_array = endeavour_version.split('.')
endeavour_major_version = version_array[0]
endeavour_minor_version = version_array[1]

#########
# Paths #
#########

endeavour_prefix = get_option('prefix')
endeavour_bindir = endeavour_prefix / get_option('bindir')
endeavour_localedir = endeavour_prefix / get_option('localedir')
endeavour_datadir = endeavour_prefix / get_option('datadir')
endeavour_pkgdatadir = endeavour_datadir / meson.project_name()
endeavour_schemadir = endeavour_datadir / 'glib-2.0' / 'schemas'

###########
# Options #
###########

if get_option('profile') == 'development'
  find_program('git')
  rev_txt = run_command('git','rev-parse','--short','HEAD', check: true).stdout().strip()
  profile = 'Devel'
  name_suffix = ' (Development)'
  rev = '-@0@'.format(rev_txt)
  application_id = 'org.gnome.Todo.Devel'
else
  profile = ''
  name_suffix = ''
  rev = ''
  application_id = 'org.gnome.Todo'
endif

enable_tracing = get_option('tracing')

development_release = endeavour_minor_version.startswith('alpha') or \
                      endeavour_minor_version.startswith('beta') or \
                      endeavour_minor_version.startswith('rc')
endeavour_debug = development_release or get_option('buildtype').contains('debug')

cc = meson.get_compiler('c')

config_h = configuration_data()

# package
set_defines = [
  ['PACKAGE', meson.project_name()],
  ['PACKAGE_NAME', meson.project_name()],
  ['PACKAGE_NAME_SUFFIX', name_suffix],
  ['MAJOR_VERSION', endeavour_major_version + '.' + '0'],
  ['PACKAGE_VERSION', endeavour_version + rev],
  ['PROFILE', profile],
  ['APPLICATION_ID', application_id],
    # i18n
  ['GETTEXT_PACKAGE', meson.project_name()],
]

foreach define: set_defines
  config_h.set_quoted(define[0], define[1])
endforeach

# development build
config_h.set('DEVELOPMENT_BUILD', profile == 'Devel')

# debug options
config_h.set10('ENABLE_TRACING', enable_tracing)

##########
# Checks #
##########

# Headers
check_headers = [
  ['HAVE_DLFCN_H', 'dlfcn.h'],
  ['HAVE_INTTYPES_H', 'inttypes.h'],
  ['HAVE_LOCALE_H', 'locale.h'],
  ['HAVE_MEMORY_H', 'memory.h'],
  ['HAVE_STDINT_H', 'stdint.h'],
  ['HAVE_STDLIB_H', 'stdlib.h'],
  ['HAVE_STRINGS_H', 'strings.h'],
  ['HAVE_STRING_H', 'string.h'],
  ['HAVE_SYS_STAT_H', 'sys/stat.h'],
  ['HAVE_SYS_TYPES_H', 'sys/types.h'],
  ['HAVE_UNISTD_H', 'unistd.h']
]

foreach header: check_headers
  config_h.set(header[0], cc.has_header(header[1]))
endforeach

# Functions
check_functions = [
  # i18n
  ['HAVE_DCGETTEXT', 'dcgettext'],
  ['HAVE_GETTEXT', 'gettext'],
  ['HAVE_ICONV', 'iconv']
]

if host_machine.system().contains('darwin')
  check_functions += [
    ['HAVE_CFLOCALECOPYCURRENT', 'CFLocaleCopyCurrent'],
    ['HAVE_CFPREFERENCESCOPYAPPVALUE', 'CFPreferencesCopyAppValue']
  ]
endif

foreach func: check_functions
  config_h.set(func[0], cc.has_function(func[1]))
endforeach

# Compiler flags
common_flags = [
  '-DHAVE_CONFIG_H',
  '-DPACKAGE_LOCALE_DIR="@0@"'.format(endeavour_localedir),
  '-DPACKAGE_DATA_DIR="@0@"'.format(endeavour_pkgdatadir),
]
compiler_flags = []

if endeavour_debug
  test_cflags = [
    '-Wno-error=unused-parameter', '-Wno-unused-parameter',
    '-Wno-error=missing-field-initializers', '-Wno-missing-field-initializers',
  ]

  foreach cflag: test_cflags
    if cc.has_argument(cflag)
      compiler_flags += [cflag]
    endif
  endforeach
endif

add_project_arguments(common_flags + compiler_flags, language: 'c')

#################
# Dependencies #
################

endeavour_deps = [
  dependency('glib-2.0', version: '>= 2.58.0'),
  dependency('gtk4', version: '>= 3.92.0'),
  dependency('libadwaita-1', version: '>= 1.8.alpha'),
  dependency('gio-2.0', version: '>= 2.43.4'),
  dependency('gmodule-export-2.0'),
  dependency('goa-1.0', version: '>= 3.2.0'),
  dependency('libecal-2.0', version: '>= 3.33.2'),
  dependency('libedataserver-1.2', version: '>= 3.32.0'),
  cc.find_library('m', required: true)
]

gnome = import('gnome')
i18n = import('i18n')
pkg = import('pkgconfig')

data_dir = meson.global_source_root() / 'data'
icons_dir = data_dir / 'icons'
po_dir = meson.global_source_root() / 'po'
src_dir = meson.global_source_root() / 'src'

###########
# Subdirs #
###########

subdir('data')
subdir('src')
subdir('po')
subdir('help')

summary({
  'Source': meson.global_source_root(),
  'Prefix': endeavour_prefix,
})

summary({
  'Debug': endeavour_debug,
  'Tracing': enable_tracing,
  'App ID': application_id,
}, section: 'Development')

gnome.post_install(
  glib_compile_schemas: true,
  gtk_update_icon_cache: true,
)
