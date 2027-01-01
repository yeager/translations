#pragma once
#include <cstddef>
void xemu_i18n_register_catalog(const char *, const unsigned char *, size_t);
void xemu_i18n_select_catalog();
const char *xemu_i18n_gettext(const char *);
