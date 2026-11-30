project(
  'gedit', 'c',
  version: '51.1',
  meson_version: '>= 0.59',
  default_options: ['warning_level=2']
)

if host_machine.system() == 'darwin'
  add_languages('objc')
endif

gnome = import('gnome')
i18n = import('i18n')
pkg_config = import('pkgconfig')
fs = import('fs')

api_version = '51'

#####
# CFLAGS
# Some flags are missing when using only the builtin warning_level meson option,
# even at the maximum level.
# The following warning_cflags suppose that warning_level=2.

# Tries to mimic the AX_COMPILER_FLAGS Autotools macro.
warning_cflags = [
  '-fno-strict-aliasing',
  '-Wundef',
  '-Wnested-externs',
  '-Wwrite-strings',
  '-Wpointer-arith',
  '-Wmissing-declarations',
  '-Wmissing-prototypes',
  '-Wstrict-prototypes',
  '-Wredundant-decls',
  '-Wno-unused-parameter',
  '-Wno-missing-field-initializers',
  '-Wdeclaration-after-statement',
  '-Wformat=2',
  '-Wold-style-definition',
  '-Wcast-align',
  '-Wformat-nonliteral',
  '-Wformat-security',

  #'-Wsign-compare',
  '-Wno-sign-compare',

  '-Wstrict-aliasing',
  '-Wshadow',
  '-Winline',
  '-Wpacked',
  '-Wmissing-format-attribute',
  '-Wmissing-noreturn',
  '-Winit-self',
  '-Wredundant-decls',
  '-Wmissing-include-dirs',
  '-Wunused-but-set-variable',
  '-Warray-bounds',
  '-Wimplicit-function-declaration',
  '-Wreturn-type',
  #'-Wswitch-enum',
  #'-Wswitch-default',
  '-Wduplicated-cond',
  '-Wduplicated-branches',
  '-Wlogical-op',
  '-Wrestrict',
  '-Wnull-dereference',
  '-Wjump-misses-init',
  '-Wdouble-promotion',
]

c_compiler = meson.get_compiler('c')
supported_warning_cflags = c_compiler.get_supported_arguments(warning_cflags)
add_project_arguments(supported_warning_cflags, language: 'c')
##### end CFLAGS

# Paths
root_include_dir = include_directories('.')
srcdir = meson.current_source_dir()

# Dependencies
gio_dep = dependency('gio-2.0', version: '>= 2.76')

gedit_deps = [
  meson.get_compiler('c').find_library('m'), # math stuff
  gio_dep,
  dependency('gtk+-3.0', version: '>= 3.22'),
  dependency('libgedit-tepl-6', version: '>= 6.15'),
  dependency('libpeas-gtk-1.0'),
]

gspell_dep = dependency('gspell-1', version: '>= 1.0')

# Configurations
config_h = configuration_data()
config_h.set_quoted('GETTEXT_PACKAGE', meson.project_name())
config_h.set_quoted('GEDIT_CONFIG_LOCALE_DIR', get_option('prefix') / get_option('localedir'))
config_h.set_quoted('LIBDIR', get_option('prefix') / get_option('libdir'))
config_h.set_quoted('DATADIR', get_option('prefix') / get_option('datadir'))
config_h.set_quoted('VERSION', meson.project_version())
config_h.set10('OS_MACOS', host_machine.system() == 'darwin')

if get_option('headerbar') == 'auto'
  config_h.set10('GEDIT_HAS_HEADERBAR', host_machine.system() != 'darwin')
else
  config_h.set10('GEDIT_HAS_HEADERBAR', get_option('headerbar') == 'yes')
endif

configure_file(
  output: 'config.h',
  configuration: config_h
)

subdir('data')
subdir('po')
subdir('gedit')
subdir('plugins')

if get_option('gtk_doc')
  subdir('docs/reference')
endif

if get_option('user_documentation')
  subdir('help')
endif

gnome.post_install(
  glib_compile_schemas: true,
  gtk_update_icon_cache: true,
  update_desktop_database: true,
)

summary('API version', api_version)
summary('Prefix', get_option('prefix'))
summary('API documentation', get_option('gtk_doc'))
summary('User documentation', get_option('user_documentation'))
summary('Require all tests', get_option('require_all_tests'))
summary('Headerbar', get_option('headerbar'))
