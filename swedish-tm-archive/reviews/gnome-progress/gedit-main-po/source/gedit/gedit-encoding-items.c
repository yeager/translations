/*
 * gedit-encoding-items.c
 * This file is part of gedit
 *
 * Copyright (C) 2014 - Jesse van den Kieboom
 *
 * This program is free software; you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation; either version 2 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program; if not, see <http://www.gnu.org/licenses/>.
 */

#include "gedit-encoding-items.h"
#include <glib/gi18n.h>
#include "gedit-settings.h"

struct _GeditEncodingItem
{
	GflsEncoding *encoding;
	gchar *name;
};

static GeditEncodingItem *
gedit_encoding_item_new (const GflsEncoding *encoding,
			 const gchar        *name)
{
	GeditEncodingItem *item = g_new0 (GeditEncodingItem, 1);

	item->encoding = gfls_encoding_copy (encoding);
	item->name = g_strdup (name);

	return item;
}

void
gedit_encoding_item_free (GeditEncodingItem *item)
{
	if (item != NULL)
	{
		gfls_encoding_free (item->encoding);
		g_free (item->name);
		g_free (item);
	}
}

const GflsEncoding *
gedit_encoding_item_get_encoding (GeditEncodingItem *item)
{
	g_return_val_if_fail (item != NULL, NULL);

	return item->encoding;
}

const gchar *
gedit_encoding_item_get_name (GeditEncodingItem *item)
{
	g_return_val_if_fail (item != NULL, NULL);

	return item->name;
}

GSList *
gedit_encoding_items_get (void)
{
	GflsEncoding *locale_encoding;
	GSList *encodings;
	GSList *items = NULL;
	GSList *l;

	encodings = gedit_settings_get_candidate_encodings (NULL);

	locale_encoding = gfls_encoding_new_from_locale ();

	for (l = encodings; l != NULL; l = l->next)
	{
		const GflsEncoding *enc = l->data;
		gchar *name;

		if (gfls_encoding_equals (enc, locale_encoding))
		{
			name = g_strdup_printf (_("Current Locale (%s)"),
						gfls_encoding_get_charset (enc));
		}
		else
		{
			name = gfls_encoding_to_string (enc);
		}

		items = g_slist_prepend (items, gedit_encoding_item_new (enc, name));
		g_free (name);
	}

	g_slist_free_full (encodings, (GDestroyNotify) gfls_encoding_free);
	gfls_encoding_free (locale_encoding);

	return g_slist_reverse (items);
}

/* ex:set ts=8 noet: */
