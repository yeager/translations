sources = []

################
# Header files #
################

configure_file(
         output: 'config.h',
  configuration: config_h
)

endeavour_incs = [
  include_directories('.')
]

################
# Source files #
################

subdir('appdata')
subdir('core')
subdir('engine')
subdir('gui')
subdir('models')
subdir('theme')

sources += 'main.c'

##############
# Endeavour #
##############

executable(
  meson.project_name(),
               sources,
  include_directories: endeavour_incs,
         dependencies: endeavour_deps,
              install: true,
          install_dir: endeavour_bindir
)
