/* gtd-sidebar-provider-group.h
 *
 * Copyright 2018-2020 Georges Basile Stavracas Neto <georges.stavracas@gmail.com>
 * Copyright 2025 Jamie Murphy <hello@itsjamie.dev>
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <http://www.gnu.org/licenses/>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#pragma once

#include "gtd-types.h"

#include <glib-object.h>
#include <gtk/gtk.h>
#include <adwaita.h>

G_BEGIN_DECLS

#define GTD_TYPE_SIDEBAR_PROVIDER_GROUP (gtd_sidebar_provider_group_get_type())

G_DECLARE_FINAL_TYPE (GtdSidebarProviderGroup, gtd_sidebar_provider_group, GTD, SIDEBAR_PROVIDER_GROUP, AdwPreferencesGroup)

GtdSidebarProviderGroup *gtd_sidebar_provider_group_new          (GtdProvider             *provider,
                                                                  gboolean                 archived);

GtdProvider             *gtd_sidebar_provider_group_get_provider (GtdSidebarProviderGroup *self);

G_END_DECLS
