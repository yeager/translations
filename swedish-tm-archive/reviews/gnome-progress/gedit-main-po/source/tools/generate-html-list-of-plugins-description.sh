#!/bin/sh
# SPDX-FileCopyrightText: 2020-2026 Sébastien Wilmet <swilmet@gnome.org>
# SPDX-License-Identifier: GPL-3.0-or-later

# This script generates an HTML list with the names and descriptions of all
# official gedit plugins.

write_list_for_plugins_dir() {
	plugins_dir="$1"

	echo '<ul>'

	for plugin_desktop_file in `find "${plugins_dir}" -name '*.plugin.desktop*'`
	do
		name=`grep -P '^Name=' "${plugin_desktop_file}" | cut -d'=' -f2`
		echo -n "  <li><strong>${name}</strong> &ndash; "

		desc=`grep -P '^Description=' "${plugin_desktop_file}" | cut -d'=' -f2`
		echo "<em>${desc}</em></li>"
	done | sort

	echo '</ul>'
}

write_content() {
	echo '<h2>Plugins</h2>'
	echo

	write_list_for_plugins_dir '../plugins'
}

write_content
