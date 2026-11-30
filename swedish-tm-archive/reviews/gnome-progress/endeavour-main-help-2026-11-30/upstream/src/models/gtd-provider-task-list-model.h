/* gtd-provider-task-list-model.h
 *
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

#include <gio/gio.h>
#include "gtd-provider.h"

G_BEGIN_DECLS

#define GTD_TYPE_PROVIDER_TASK_LIST_MODEL (gtd_provider_task_list_model_get_type())
G_DECLARE_FINAL_TYPE (GtdProviderTaskListModel, gtd_provider_task_list_model, GTD, PROVIDER_TASK_LIST_MODEL, GObject)

GtdProviderTaskListModel*     gtd_provider_task_list_model_new (GtdProvider *provider,
                                                                gboolean     archived);
G_END_DECLS
