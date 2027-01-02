<?php

declare(strict_types=1);

/*
 You may not change or alter any portion of this comment or credits
 of supporting developers from this source code or any supporting source code
 which is considered copyrighted (c) material of the original comment or credit authors.

 This program is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
*/

/**
 * wgTransifex module for xoops
 *
 * @copyright      2020 XOOPS Project (https://xooops.org)
 * @license        GPL 2.0 or later
 * @since          1.0
 * @min_xoops      2.5.9
 * @author         Goffy - Email:<webmaster@wedega.com> - Website:<https://wedega.com> / <https://xoops.org>
 */
require_once __DIR__ . '/admin.php';
// ---------------- Main ----------------
\define('_MA_WGTRANSIFEX_INDEX', 'Hem');
\define('_MA_WGTRANSIFEX_TITLE', 'wgTransifex');
\define('_MA_WGTRANSIFEX_DESC', 'Denna modul hanterar språkpaket som hämtats från Transifex');
\define('_MA_WGTRANSIFEX_INDEX_DESC','Välkommen till startsidan för modulen wgTransifex!<br>Här vill vi erbjuda dig flera språkpaket. Skicka en begäran om ett paket saknas.');
\define('_MA_WGTRANSIFEX_DETAILS', 'Visa detaljer');
\define('_MA_WGTRANSIFEX_BROKEN', 'Anmäl som trasigt');
\define('_MA_WGTRANSIFEX_INVALID_PARAM', 'Ogiltig parameter');
\define('_MA_WGTRANSIFEX_NOPERM', 'Du saknar nödvändiga behörigheter');
\define('_MA_WGTRANSIFEX_FORM_OK', 'Sparat');
\define('_MA_WGTRANSIFEX_FORM_SURE_BROKEN', 'Vill du verkligen anmäla detta som trasigt: <b><span style=\'color : Red;\'>%s </span></b>');
\define('_MA_WGTRANSIFEX_FILTER_HIDE', 'Dölj filter');
\define('_MA_WGTRANSIFEX_FILTER_SHOW', 'Visa filter');
\define('_MA_WGTRANSIFEX_FILTER_RESULT', 'Filterresultat');
// ---------------- Contents ----------------
// Project
\define('_MA_WGTRANSIFEX_PROJECT', 'Projekt');
\define('_MA_WGTRANSIFEX_PROJECTS', 'Projekt');
\define('_MA_WGTRANSIFEX_PROJECTS_TITLE', 'Översikt över Transifex-projekt');
\define('_MA_WGTRANSIFEX_PROJECTS_DESC', 'Översikt över projekt som finns på Transifex');
\define('_MA_WGTRANSIFEX_PROJECTS_LIST', 'Projektlista');
\define('_MA_WGTRANSIFEX_PROJECTS_REFRESH', 'Hämta aktuell projektlista från Transifex');
// Caption of Project
\define('_MA_WGTRANSIFEX_PROJECT_ID', 'ID');
\define('_MA_WGTRANSIFEX_PROJECT_DESCRIPTION', 'Beskrivning');
\define('_MA_WGTRANSIFEX_PROJECT_SOURCE_LANGUAGE_CODE', 'Källspråkets kod');
\define('_MA_WGTRANSIFEX_PROJECT_TXRESOURCES', 'Resurser på Transifex');
\define('_MA_WGTRANSIFEX_PROJECT_LAST_UPDATED', 'Senaste projektuppdatering på Transifex');
\define('_MA_WGTRANSIFEX_PROJECT_TEAMS', 'Team på Transifex');
\define('_MA_WGTRANSIFEX_PROJECT_SLUG', 'Slugg');
\define('_MA_WGTRANSIFEX_PROJECT_NAME', 'Namn');
\define('_MA_WGTRANSIFEX_PROJECT_DATE', 'Datum');
\define('_MA_WGTRANSIFEX_PROJECT_SUBMITTER', 'Inskickat av');
\define('_MA_WGTRANSIFEX_PROJECT_STATUS', 'Status');
// Package
\define('_MA_WGTRANSIFEX_PACKAGE', 'Paket');
\define('_MA_WGTRANSIFEX_PACKAGES', 'Paket');
\define('_MA_WGTRANSIFEX_PACKAGES_TITLE', 'Lista över tillgängliga paket');
\define('_MA_WGTRANSIFEX_PACKAGES_DESC', 'Paketbeskrivning');
\define('_MA_WGTRANSIFEX_PACKAGES_LIST', 'Paketlista');
\define('_MA_WGTRANSIFEX_PACKAGE_DETAILS', 'Paketdetaljer');
\define('_AM_WGTRANSIFEX_PACKAGE_SEARCH', 'Sök efter paket');
// Caption of Package
\define('_MA_WGTRANSIFEX_PACKAGE_ID', 'ID');
\define('_MA_WGTRANSIFEX_PACKAGE_NAME', 'Språkpaketets namn');
\define('_MA_WGTRANSIFEX_PACKAGE_DESC', 'Beskrivning');
\define('_MA_WGTRANSIFEX_PACKAGE_LANG_ID', 'Språk');
\define('_MA_WGTRANSIFEX_PACKAGE_DATE', 'Skapandedatum');
\define('_MA_WGTRANSIFEX_PACKAGE_SUBMITTER', 'Inskickat av');
\define('_MA_WGTRANSIFEX_PACKAGE_STATUS', 'Status');
\define('_MA_WGTRANSIFEX_PACKAGE_TRAPERC', 'Översatt andel');
\define('_MA_WGTRANSIFEX_INDEX_THEREARE', 'Antal paket: %s');
\define('_MA_WGTRANSIFEX_INDEX_LATEST_LIST', 'Lista över de senaste språkpaketen');
// Languages
\define('_MA_WGTRANSIFEX_LANGUAGES', 'Språk');
\define('_MA_WGTRANSIFEX_LANGUAGES_TITLE', 'Lista över aktuella språk i databasen');
\define('_MA_WGTRANSIFEX_LANGUAGE_FLAG', 'Flagga');
\define('_MA_WGTRANSIFEX_LANGUAGE_NAME', 'Språknamn');
\define('_MA_WGTRANSIFEX_LANGUAGE_CODE', 'Språkkod');
\define('_MA_WGTRANSIFEX_LANGUAGE_ISO_639_1', 'Kort språkkod');
\define('_MA_WGTRANSIFEX_LANGUAGE_FOLDER', 'Språkmappens namn');
// download
\define('_MA_WGTRANSIFEX_DOWNLOAD_PACKAGE', 'Hämta paket');
\define('_MA_WGTRANSIFEX_DOWNLOAD_ERR_NOFILE', 'Fel: hämtningsfilen hittades inte');
//requests
\define('_MA_WGTRANSIFEX_REQUESTS', 'Begäranden');
\define('_MA_WGTRANSIFEX_REQUEST_NEW', 'Begär ett nytt språkpaket');
\define('_MA_WGTRANSIFEX_REQUEST_NEW_DESC', 'Hittade du inte det du sökte? Berätta det gärna för oss');
\define('_MA_WGTRANSIFEX_REQUEST_ERR_EXIST1', 'En begäran finns redan! Vänta tills språkpaketet har släppts!');
\define('_MA_WGTRANSIFEX_REQUEST_ERR_EXIST2', 'Språkpaketet finns redan! Kontrollera listan över språkpaket!');
// Admin link
\define('_MA_WGTRANSIFEX_ADMIN', 'Administration');
// ---------------- End ----------------
