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
require_once __DIR__ . '/common.php';
require_once __DIR__ . '/main.php';
// ---------------- Admin Index ----------------
\define('_AM_WGTRANSIFEX_STATISTICS', 'Statistik');
// There are
\define('_AM_WGTRANSIFEX_THEREARE_PROJECTS', 'Antal projekt i databasen: <span class=\'bold\'>%s</span>');
\define('_AM_WGTRANSIFEX_THEREARE_RESOURCES', 'Antal resurser i databasen: <span class=\'bold\'>%s</span>');
\define('_AM_WGTRANSIFEX_THEREARE_SETTINGS', 'Antal inställningar i databasen: <span class=\'bold\'>%s</span>');
\define('_AM_WGTRANSIFEX_THEREARE_LANGUAGES', 'Antal språk i databasen: <span class=\'bold\'>%s</span>');
\define('_AM_WGTRANSIFEX_THEREARE_TRANSLATIONS', 'Antal översättningar i databasen: <span class=\'bold\'>%s</span>');
\define('_AM_WGTRANSIFEX_THEREARE_PACKAGES', 'Antal paket i databasen: <span class=\'bold\'>%s</span>');
\define('_AM_WGTRANSIFEX_THEREARE_REQUESTS', 'Antal begäranden i databasen: <span class=\'bold\'>%s</span>');
// ---------------- Admin Files ----------------
// There aren't
\define('_AM_WGTRANSIFEX_THEREARENT_PROJECTS', 'Det finns inga projekt');
\define('_AM_WGTRANSIFEX_THEREARENT_RESOURCES', 'Det finns inga resurser');
\define('_AM_WGTRANSIFEX_THEREARENT_SETTINGS', 'Det finns inga inställningar');
\define('_AM_WGTRANSIFEX_THEREARENT_LANGUAGES', 'Det finns inga språk');
\define('_AM_WGTRANSIFEX_THEREARENT_TRANSLATIONS', 'Det finns inga översättningar');
\define('_AM_WGTRANSIFEX_THEREARENT_PACKAGES', 'Det finns inga paket');
\define('_AM_WGTRANSIFEX_THEREARENT_REQUESTS', 'Det finns inga begäranden');
\define('_AM_WGTRANSIFEX_THEREARENT_MODULEIMAGES', 'Det finns inga modulbilder');
// Save/Delete
\define('_AM_WGTRANSIFEX_FORM_OK', 'Sparat');
\define('_AM_WGTRANSIFEX_FORM_DELETE_OK', 'Borttaget');
\define('_AM_WGTRANSIFEX_FORM_DELETE_ERROR', 'Fel vid borttagning');
\define('_AM_WGTRANSIFEX_FORM_SURE_DELETE', 'Vill du verkligen ta bort: <b><span style=\'color : Red;\'>%s </span></b>');
\define('_AM_WGTRANSIFEX_FORM_SURE_RENEW', 'Vill du verkligen uppdatera: <b><span style=\'color : Red;\'>%s </span></b>');
\define('_AM_WGTRANSIFEX_INVALID_PARAM', 'Ogiltig parameter');
//Transifex
\define('_AM_WGTRANSIFEX_READTX', 'Läs in data från Transifex');
\define('_AM_WGTRANSIFEX_READTX_PROJECTS', 'Läs in alla projekt från Transifex');
\define('_AM_WGTRANSIFEX_READTX_RESOURCES', 'Läs in resurser från Transifex');
\define('_AM_WGTRANSIFEX_READTX_RESOURCES_ALL', 'Läs in resurser för alla projekt från Transifex');
\define('_AM_WGTRANSIFEX_READTX_TRANSLATIONS', 'Läs in översättningar från Transifex');
\define('_AM_WGTRANSIFEX_READTX_TRANSLATIONS_ALL', 'Läs in alla översättningar för alla projekt från Transifex');
\define('_AM_WGTRANSIFEX_READTX_TRANSLATIONS_MISS', 'Läs in saknade översättningar för projekt från Transifex');
\define('_AM_WGTRANSIFEX_CHECKTX_TRANSLATIONS', 'Kontrollera datum för de senaste översättningarna från Transifex');
//\define('_AM_WGTRANSIFEX_READTX_LANGUAGES', 'Read all languages from Transifex');
\define('_AM_WGTRANSIFEX_READTX_OK', 'Inläsningen av data från Transifex har slutförts');
\define('_AM_WGTRANSIFEX_READTX_NODATA', 'Inläsningen av data från Transifex är klar: inga data hittades');
\define('_AM_WGTRANSIFEX_READTX_ERROR', 'Fel vid inläsning av data från Transifex');
\define('_AM_WGTRANSIFEX_READTX_ERROR_API', 'Fel vid datautbyte med Transifex: ');
\define('_AM_WGTRANSIFEX_READTX_ERROR_API_401', 'Fel vid datautbyte med Transifex: autentisering krävs');
\define('_AM_WGTRANSIFEX_READTX_ERROR_API_403', 'Fel vid datautbyte med Transifex: åtkomst nekad');
\define('_AM_WGTRANSIFEX_READTX_ERROR_API_404', 'Fel vid datautbyte med Transifex: filen hittades inte');
\define('_AM_WGTRANSIFEX_READTX_ERROR_API_405', 'Fel vid datautbyte med Transifex: metoden är inte tillåten');
//\define('_AM_WGTRANSIFEX_TRANSIFEX_ACTION', 'Transifex actions');
\define('_AM_WGTRANSIFEX_READTX_PROJECT', 'Läs in detta projekt från Transifex');
\define('_AM_WGTRANSIFEX_READTX_RESOURCE', 'Läs in denna resurs från Transifex');
\define('_AM_WGTRANSIFEX_READTX_TRANSLATION', 'Läs in denna översättning från Transifex');
\define('_AM_WGTRANSIFEX_CHECKTX_TRANSLATION_OK', 'Översättningen är den senaste versionen: ');
\define('_AM_WGTRANSIFEX_CHECKTX_TRANSLATION_OUTDATED', 'Översättningen är föråldrad: ');
// Buttons
\define('_AM_WGTRANSIFEX_ADD_PROJECT', 'Lägg till nytt projekt');
\define('_AM_WGTRANSIFEX_ADD_RESOURCE', 'Lägg till ny resurs');
\define('_AM_WGTRANSIFEX_ADD_SETTING', 'Lägg till ny inställning');
\define('_AM_WGTRANSIFEX_ADD_LANGUAGE', 'Lägg till nytt språk');
\define('_AM_WGTRANSIFEX_ADD_TRANSLATION', 'Lägg till ny översättning');
\define('_AM_WGTRANSIFEX_ADD_PACKAGE', 'Skapa nytt paket');
\define('_AM_WGTRANSIFEX_ADD_REQUEST', 'Lägg till ny begäran');
\define('_AM_WGTRANSIFEX_ADD_MODULEIMAGES', 'Lägg till ny bild');
// Lists
\define('_AM_WGTRANSIFEX_PROJECTS_LIST', 'Projektlista');
\define('_AM_WGTRANSIFEX_RESOURCES_LIST', 'Lista över projekt med resurser');
\define('_AM_WGTRANSIFEX_SETTINGS_LIST', 'Inställningslista');
\define('_AM_WGTRANSIFEX_LANGUAGES_LIST', 'Språklista');
\define('_AM_WGTRANSIFEX_TRANSLATIONS_LIST', 'Lista över projekt med översättningar');
\define('_AM_WGTRANSIFEX_PACKAGES_LIST', 'Paketlista');
\define('_AM_WGTRANSIFEX_REQUESTS_LIST', 'Lista över begäranden');
\define('_AM_WGTRANSIFEX_MODULEIMAGES_LIST', 'Lista över modulbilder');
// ---------------- Admin Classes ----------------
// Project add/edit
\define('_AM_WGTRANSIFEX_PROJECT_ADD', 'Lägg till projekt');
\define('_AM_WGTRANSIFEX_PROJECT_EDIT', 'Redigera projekt');
// Elements of Project
\define('_AM_WGTRANSIFEX_PROJECT_ID', 'ID');
\define('_AM_WGTRANSIFEX_PROJECT_DESCRIPTION', 'Beskrivning');
\define('_AM_WGTRANSIFEX_PROJECT_SOURCE_LANGUAGE_CODE', 'Källspråkets kod');
\define('_AM_WGTRANSIFEX_PROJECT_SLUG', 'Slugg');
\define('_AM_WGTRANSIFEX_PROJECT_NAME', 'Projektnamn');
\define('_AM_WGTRANSIFEX_PROJECT_TXRESOURCES', 'Resurser på Transifex');
\define('_AM_WGTRANSIFEX_PROJECT_LAST_UPDATED', 'Senaste projektuppdatering på Transifex');
\define('_AM_WGTRANSIFEX_PROJECT_TEAMS', 'Team på Transifex');
\define('_AM_WGTRANSIFEX_PROJECT_LOCRES', 'Lokala resurser');
\define('_AM_WGTRANSIFEX_PROJECT_DATE', 'Datum');
\define('_AM_WGTRANSIFEX_PROJECT_SUBMITTER', 'Inskickat av');
\define('_AM_WGTRANSIFEX_PROJECT_ARCHIVED', 'Arkiverat på Transifex');
\define('_AM_WGTRANSIFEX_PROJECT_STATUS', 'Status');
\define('_AM_WGTRANSIFEX_PROJECT_SELECT', 'Välj ett projekt');
\define('_AM_WGTRANSIFEX_PROJECT_RESOURCES', '%p   (%s resurser)');
\define('_AM_WGTRANSIFEX_PROJECT_LANGUAGES', '%p – %l  (%t översättningar)');
\define('_AM_WGTRANSIFEX_PROJECT_PKG_FORM', 'Skapa paket direkt från Transifex');
\define('_AM_WGTRANSIFEX_PROJECT_PKG', 'Observera');
\define('_AM_WGTRANSIFEX_PROJECT_CLONE', 'Klona resurser till ett annat projekt');
\define('_AM_WGTRANSIFEX_PROJECT_CLONENEW', 'Klona resurser till ett nytt projekt');
\define('_AM_WGTRANSIFEX_PROJECT_TYPE', 'Projekttyp');
\define('_AM_WGTRANSIFEX_PROJECT_LOGO', 'Standardlogotyp för projekt');
// Resource add/edit
\define('_AM_WGTRANSIFEX_RESOURCE_ADD', 'Lägg till resurs');
\define('_AM_WGTRANSIFEX_RESOURCE_EDIT', 'Redigera resurs');
\define('_AM_WGTRANSIFEX_RESOURCES_SHOW', 'Visa resurser');
\define('_AM_WGTRANSIFEX_RESOURCES_SURE_DELETEALL', 'Vill du verkligen ta bort alla resurser och översättningar från %s');
\define('_AM_WGTRANSIFEX_RESOURCES_UPLOADTX', 'Ladda upp resurser till Transifex');
\define('_AM_WGTRANSIFEX_RESOURCES_UPLOADTX_TEST', 'Testdata för uppladdning av resurser till Transifex');
\define('_AM_WGTRANSIFEX_RESOURCES_READM', 'Läs in resurser från en befintlig modul');
// Elements of Resource
\define('_AM_WGTRANSIFEX_RESOURCES_NB', 'Antal resurser');
\define('_AM_WGTRANSIFEX_RESOURCE_ID', 'ID');
\define('_AM_WGTRANSIFEX_RESOURCE_SOURCE_LANGUAGE_CODE', 'Källspråkets kod');
\define('_AM_WGTRANSIFEX_RESOURCE_NAME', 'Namn');
\define('_AM_WGTRANSIFEX_RESOURCE_I18N_TYPE', 'Internationaliseringstyp');
\define('_AM_WGTRANSIFEX_RESOURCE_PRIORITY', 'Prioritet');
\define('_AM_WGTRANSIFEX_RESOURCE_SLUG', 'Slugg');
\define('_AM_WGTRANSIFEX_RESOURCE_CATEGORIES', 'Kategorier');
\define('_AM_WGTRANSIFEX_RESOURCE_METADATA', 'Metadata');
\define('_AM_WGTRANSIFEX_RESOURCE_DATE', 'Datum');
\define('_AM_WGTRANSIFEX_RESOURCE_SUBMITTER', 'Inskickat av');
\define('_AM_WGTRANSIFEX_RESOURCE_STATUS', 'Status');
\define('_AM_WGTRANSIFEX_RESOURCE_PRO_ID', 'Projekt');
// Setting add/edit
\define('_AM_WGTRANSIFEX_SETTING_ADD', 'Lägg till inställning');
\define('_AM_WGTRANSIFEX_SETTING_EDIT', 'Redigera inställning');
// Elements of Setting
\define('_AM_WGTRANSIFEX_SETTING_ID', 'ID');
\define('_AM_WGTRANSIFEX_SETTING_ORGANIZATION', 'Organisationsslugg');
\define('_AM_WGTRANSIFEX_SETTING_USERNAME', _AM_WGTRANSIFEX_SETTING_ORGANIZATION);
\define('_AM_WGTRANSIFEX_SETTING_TOKEN', 'API-token');
\define('_AM_WGTRANSIFEX_SETTING_PASSWORD', _AM_WGTRANSIFEX_SETTING_TOKEN);
\define('_AM_WGTRANSIFEX_SETTING_TOKEN_MASKED', 'API-token (maskerad)');
\define('_AM_WGTRANSIFEX_SETTING_INCOMPLETE', 'Ange först en organisationsslugg och API-token för Transifex i inställningarna.');
\define('_AM_WGTRANSIFEX_SETTING_OPTIONS', 'Alternativ');
\define('_AM_WGTRANSIFEX_SETTING_DATE', 'Datum');
\define('_AM_WGTRANSIFEX_SETTING_SUBMITTER', 'Inskickat av');
\define('_AM_WGTRANSIFEX_SETTING_PRIMARY', 'Primär');
\define('_AM_WGTRANSIFEX_SETTING_PRIMARY_DESC', 'Typen ”Primär” bör användas av administratörer');
\define('_AM_WGTRANSIFEX_SETTING_REQUEST', 'Begäran');
\define('_AM_WGTRANSIFEX_SETTING_REQUEST_DESC', 'Välj ”Begäran” om du har ett eget Transifex-konto för användarnas begäranden');
// Language add/edit
\define('_AM_WGTRANSIFEX_LANGUAGE_ADD', 'Lägg till språk');
\define('_AM_WGTRANSIFEX_LANGUAGE_EDIT', 'Redigera språk');
// Elements of Language
\define('_AM_WGTRANSIFEX_LANGUAGE_ID', 'ID');
\define('_AM_WGTRANSIFEX_LANGUAGE_NAME', 'Namn');
\define('_AM_WGTRANSIFEX_LANGUAGE_CODE', 'Kod');
\define('_AM_WGTRANSIFEX_LANGUAGE_FOLDER', 'Mapp');
\define('_AM_WGTRANSIFEX_LANGUAGE_DATE', 'Datum');
\define('_AM_WGTRANSIFEX_LANGUAGE_SUBMITTER', 'Inskickat av');
\define('_AM_WGTRANSIFEX_LANGUAGE_ISO_639_1', 'ISO 639-1');
\define('_AM_WGTRANSIFEX_LANGUAGE_ISO_639_2', 'ISO 639-2');
\define('_AM_WGTRANSIFEX_LANGUAGE_FLAG', 'Flagga');
\define('_AM_WGTRANSIFEX_LANGUAGE_FLAG_UPLOADS', 'Befintliga flaggor i uppladdningskatalogen: %s');
\define('_AM_WGTRANSIFEX_LANGUAGE_PRIMARY', 'Primärt språk');
\define('_AM_WGTRANSIFEX_LANGUAGE_SETPRIMARY', 'Ange som primärt språk');
\define('_AM_WGTRANSIFEX_LANGUAGE_ONLINE', 'Språk online');
\define('_AM_WGTRANSIFEX_LANGUAGE_SETONLINE', 'Publicera');
\define('_AM_WGTRANSIFEX_LANGUAGE_SETONLINE_ALL', 'Publicera alla');
\define('_AM_WGTRANSIFEX_LANGUAGE_SETOFFLINE', 'Avpublicera');
\define('_AM_WGTRANSIFEX_LANGUAGE_SETOFFLINE_ALL', 'Avpublicera alla');
\define('_AM_WGTRANSIFEX_LANGUAGE_MENU', 'Språkpaket: %s');
// Translation add/edit
\define('_AM_WGTRANSIFEX_TRANSLATION_ADD', 'Lägg till översättning');
\define('_AM_WGTRANSIFEX_TRANSLATION_EDIT', 'Redigera översättning');
\define('_AM_WGTRANSIFEX_TRANSLATIONS_SHOW', 'Visa översättningar');
\define('_AM_WGTRANSIFEX_TRANSLATIONS_SHOWMORE', 'Visa fler översättningar');
\define('_AM_WGTRANSIFEX_TRANSLATIONS_DELETE', 'Ta bort översättningar');
\define('_AM_WGTRANSIFEX_TRANSLATIONS_DELETE_SURE', 'Ta bort alla översättningar för projektet: %s');
// Elements of Translation
\define('_AM_WGTRANSIFEX_TRANSLATIONS_NB', 'Antal översättningar');
\define('_AM_WGTRANSIFEX_TRANSLATION_ID', 'ID');
\define('_AM_WGTRANSIFEX_TRANSLATION_PRO_ID', 'Projekt');
\define('_AM_WGTRANSIFEX_TRANSLATION_RES_ID', 'Resurser');
\define('_AM_WGTRANSIFEX_TRANSLATION_LANG_ID', 'Språk');
\define('_AM_WGTRANSIFEX_TRANSLATION_CONTENT', 'Innehåll');
\define('_AM_WGTRANSIFEX_TRANSLATION_MIMETYPE', 'MIME-typ');
\define('_AM_WGTRANSIFEX_TRANSLATION_LOCAL', 'Lokal sökväg/namn');
\define('_AM_WGTRANSIFEX_TRANSLATION_STATUS', 'Status');
\define('_AM_WGTRANSIFEX_TRANSLATION_DATE', 'Datum');
\define('_AM_WGTRANSIFEX_TRANSLATION_SUBMITTER', 'Inskickat av');
\define('_AM_WGTRANSIFEX_TRANSLATION_STATS', 'Statistik');
\define('_AM_WGTRANSIFEX_TRANSLATION_PROOFREAD', 'Korrekturlästa');
\define('_AM_WGTRANSIFEX_TRANSLATION_PROOFREAD_PERC', 'Korrekturläst andel');
\define('_AM_WGTRANSIFEX_TRANSLATION_REVIEWED', 'Granskade');
\define('_AM_WGTRANSIFEX_TRANSLATION_REVIEWED_PERC', 'Granskad andel');
\define('_AM_WGTRANSIFEX_TRANSLATION_COMPLETED', 'Slutförd');
\define('_AM_WGTRANSIFEX_TRANSLATION_TRANSLATED_WORDS', 'Översatta ord');
\define('_AM_WGTRANSIFEX_TRANSLATION_UNTRANSLATED_WORDS', 'Oöversatta ord');
//\define('_AM_WGTRANSIFEX_TRANSLATION_LAST_COMMITER', 'Commiter');
\define('_AM_WGTRANSIFEX_TRANSLATION_TRANSLATED_ENT', 'Översatta strängar');
\define('_AM_WGTRANSIFEX_TRANSLATION_UNTRANSLATED_ENT', 'Oöversatta strängar');
\define('_AM_WGTRANSIFEX_TRANSLATION_LAST_UPDATE', 'Senaste uppdatering');
// Package add/edit
\define('_AM_WGTRANSIFEX_PACKAGE_ADD', 'Skapa nytt paket');
\define('_AM_WGTRANSIFEX_PACKAGE_EDIT', 'Redigera paket');
\define('_AM_WGTRANSIFEX_PACKAGES_AUTOCREATE', 'Skapa alla tillgängliga paket automatiskt');
\define('_AM_WGTRANSIFEX_PACKAGES_ERROR', 'Fel när språkpaket skapades');
// Elements of Package
\define('_AM_WGTRANSIFEX_PACKAGE_ID', 'ID');
\define('_AM_WGTRANSIFEX_PACKAGE_NAME', 'Namn');
\define('_AM_WGTRANSIFEX_PACKAGE_DESC', 'Beskrivning');
\define('_AM_WGTRANSIFEX_PACKAGE_PRO_ID', 'Projekt');
\define('_AM_WGTRANSIFEX_PACKAGE_LANG_ID', 'Språk');
\define('_AM_WGTRANSIFEX_PACKAGE_DATE', 'Datum och tid');
\define('_AM_WGTRANSIFEX_PACKAGE_SUBMITTER', 'Inskickat av');
\define('_AM_WGTRANSIFEX_PACKAGE_STATUS', 'Status');
\define('_AM_WGTRANSIFEX_PACKAGE_VERSION', 'Version');
\define('_AM_WGTRANSIFEX_PACKAGE_VERSION_OUTDATED', 'Föråldrad version');
\define('_AM_WGTRANSIFEX_PACKAGE_VERSION_LAST', 'Senaste version');
\define('_AM_WGTRANSIFEX_PACKAGE_ERROR_NODATA', 'Det begärda projektet/språket är inte tillgängligt. Hämta det först');
\define('_AM_WGTRANSIFEX_PACKAGE_ZIPFILE', 'Skapa automatiskt en zip-fil av språkpaketet');
\define('_AM_WGTRANSIFEX_PACKAGE_ZIP', 'Zip-filens namn');
\define('_AM_WGTRANSIFEX_PACKAGE_LOGO', 'Logotyp');
\define('_AM_WGTRANSIFEX_PACKAGE_LOGO_UPLOADS', 'Befintliga logotyper i uppladdningskatalogen: %s');
\define('_AM_WGTRANSIFEX_PACKAGE_DOWNLOAD', 'Vill du hämta filer från Transifex?');
\define('_AM_WGTRANSIFEX_PACKAGE_DOWNLOAD_DESC', "Observera: \n<ul><li>om ja: saknade resurser och översättningar hämtas och befintliga resurser och översättningar skrivs över!</li>\n<li>om nej: resurser och översättningar måste ha hämtats i förväg, annars blir paketet ofullständigt!</li></ul>\n");
\define('_AM_WGTRANSIFEX_PACKAGE_TRAPERC', 'Andel färdiga översättningar');
\define('_AM_WGTRANSIFEX_PACKAGE_TRAPERC_MIN', 'Minsta andel färdiga översättningar');
// Broken
\define('_AM_WGTRANSIFEX_BROKEN_RESULT', 'Trasiga poster i tabellen %s');
\define('_AM_WGTRANSIFEX_BROKEN_NODATA', 'Inga trasiga poster i tabellen %s');
\define('_AM_WGTRANSIFEX_BROKEN_TABLE', 'Tabell');
\define('_AM_WGTRANSIFEX_BROKEN_KEY', 'Nyckelfält');
\define('_AM_WGTRANSIFEX_BROKEN_KEYVAL', 'Nyckelvärde');
\define('_AM_WGTRANSIFEX_BROKEN_MAIN', 'Huvudinformation');
// Request add/edit
\define('_AM_WGTRANSIFEX_REQUEST_ADD', 'Lägg till begäran');
\define('_AM_WGTRANSIFEX_REQUEST_EDIT', 'Redigera begäran');
// Elements of Request
\define('_AM_WGTRANSIFEX_REQUEST_ID', 'ID');
\define('_AM_WGTRANSIFEX_REQUEST_PROJECT', 'Projekt');
\define('_AM_WGTRANSIFEX_REQUEST_LANGUAGE', 'Språk');
\define('_AM_WGTRANSIFEX_REQUEST_STATUS', 'Status');
\define('_AM_WGTRANSIFEX_REQUEST_STATUSDATE', 'Datum och tid för status');
\define('_AM_WGTRANSIFEX_REQUEST_STATUSUID', 'Användar-ID för status');
\define('_AM_WGTRANSIFEX_REQUEST_DATE', 'Datum och tid');
\define('_AM_WGTRANSIFEX_REQUEST_SUBMITTER', 'Inskickat av');
\define('_AM_WGTRANSIFEX_REQUEST_PROJECT_NOTINLIST', '--- Finns inte i listan ---');
\define('_AM_WGTRANSIFEX_REQUEST_INFO', 'Finns inte i listan');
\define('_AM_WGTRANSIFEX_REQUEST_INFO_DESC', 'Om projektet eller modulen du vill ha saknas i listan anger du namnet här');
// bulk actions
\define('_AM_WGTRANSIFEX_BULKACTION_INFO1', 'Med massåtgärder kan du utföra flera åtgärder samtidigt. Använd denna funktion endast om du är förtrogen med modulens funktioner!');
\define('_AM_WGTRANSIFEX_BULKACTION_INFO2', 'Observera: Vid massåtgärder kan olika PHP-fel uppstå (t.ex. att tidsgränsen för PHP överskrids). Om du startar om massåtgärderna fortsätter modulen från den senaste avbrottspunkten.');
\define('_AM_WGTRANSIFEX_BULKACTION_DESC', 'Beskrivning');
\define('_AM_WGTRANSIFEX_BULKACTION_DESC_RES', 'Masshämtning av resurser: resurserna för de projekt som finns för närvarande hämtas');
\define('_AM_WGTRANSIFEX_BULKACTION_DESC_TRA', 'Masshämtning av översättningar: flera projekt med flera språk kan hämtas samtidigt');
\define('_AM_WGTRANSIFEX_BULKACTION_DESC_PKG', 'Massgenerering av paket: paket för flera projekt och flera språk kan skapas samtidigt. Du kan ange en lägsta andel färdiga översättningar.');
// General
\define('_AM_WGTRANSIFEX_FORM_UPLOAD', 'Ladda upp fil');
\define('_AM_WGTRANSIFEX_FORM_UPLOAD_NEW', 'Ladda upp ny fil: ');
\define('_AM_WGTRANSIFEX_FORM_UPLOAD_SIZE', 'Största filstorlek: ');
\define('_AM_WGTRANSIFEX_FORM_UPLOAD_SIZE_MB', 'MB');
\define('_AM_WGTRANSIFEX_FORM_UPLOAD_IMG_WIDTH', 'Största bildbredd: ');
\define('_AM_WGTRANSIFEX_FORM_UPLOAD_IMG_HEIGHT', 'Största bildhöjd: ');
\define('_AM_WGTRANSIFEX_FORM_IMAGE_PATH', 'Filer i %s :');
\define('_AM_WGTRANSIFEX_FORM_ACTION', 'Åtgärd');
\define('_AM_WGTRANSIFEX_FORM_EDIT', 'Ändring');
\define('_AM_WGTRANSIFEX_FORM_DELETE', 'Rensa');
// Status
\define('_AM_WGTRANSIFEX_STATUS_NONE', 'Ingen status');
\define('_AM_WGTRANSIFEX_STATUS_OFFLINE', 'Väntar');
\define('_AM_WGTRANSIFEX_STATUS_SUBMITTED', 'Inskickad');
\define('_AM_WGTRANSIFEX_STATUS_APPROVED', 'Godkänd');
\define('_AM_WGTRANSIFEX_STATUS_READTX', 'Inläst från Transifex');
\define('_AM_WGTRANSIFEX_STATUS_BROKEN', 'Trasigt');
\define('_AM_WGTRANSIFEX_STATUS_CREATED', 'Paket tillgängligt');
\define('_AM_WGTRANSIFEX_STATUS_ARCHIVED', 'Projektet är arkiverat på Transifex');
\define('_AM_WGTRANSIFEX_STATUS_DELETEDTX', 'Projektet finns inte på Transifex');
\define('_AM_WGTRANSIFEX_STATUS_READTXNEW', 'Nytt från Transifex');
\define('_AM_WGTRANSIFEX_STATUS_PENDING', 'Väntar');
\define('_AM_WGTRANSIFEX_STATUS_OUTDATED', 'Föråldrad');
\define('_AM_WGTRANSIFEX_STATUS_LOCAL', 'Lokala data');
// Project types
\define('_AM_WGTRANSIFEX_PROTYPE_NONE', 'Inte definierad');
\define('_AM_WGTRANSIFEX_PROTYPE_MODULE', 'Ladda upp från modul');
\define('_AM_WGTRANSIFEX_PROTYPE_CORE', 'XOOPS kärna');
// Upload to transifex
\define('_AM_WGTRANSIFEX_UPLOADTX_ERR_PROTYPE', 'Fel: projekttypen är inte definierad');
\define('_AM_WGTRANSIFEX_UPLOADTX_ERR_DIR', 'Fel: katalogen för inläsning av filer hittades inte: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_SUMMARY', 'Sammanfattning av uppladdningen');
\define('_AM_WGTRANSIFEX_UPLOADTX_SUCCESS', 'Lyckade uppladdningar: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_ERRORS', 'Uppladdningsfel: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_SKIPPED', 'Överhoppade uppladdningar: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_DETAILS', 'Detaljer: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_NOTSTARTED', 'Uppladdningen har inte startat');
\define('_AM_WGTRANSIFEX_UPLOADTX_FILENOTFOUND', 'Filen hittades inte: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_RESNOTEXISTS', 'Resursen finns inte: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_RESEXISTS', 'Resursen finns redan: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_RESEXISTSSKIP', 'Överhoppad – resursen finns redan: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_FILEUPLOADED', 'Filen har laddats upp: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_FILEUPLOADSKIP', 'Filuppladdningen hoppades över: ');
\define('_AM_WGTRANSIFEX_UPLOADTX_CHECK_NOERRORS', 'Kontrollen är klar – inga fel hittades');
\define('_AM_WGTRANSIFEX_UPLOADTX_MODULE', 'Välj källmodul');
// modules images
\define('_AM_WGTRANSIFEX_MODULEIMAGES_UPLOADS', 'Befintliga modulbilder i uppladdningsmappen');
\define('_AM_WGTRANSIFEX_MODULEIMAGES_GH_TITLE', 'Bilder på GitHub XoopsModules25x/moduleimages');
\define('_AM_WGTRANSIFEX_MODULEIMAGES_GH_INFO', "XOOPS-utvecklarna kan lagra modulbilden på GitHub <a href=\"https://github.com/XoopsModules25x/moduleimages\" title=\"Github\" target=\"_blank\">XoopsModules25x/moduleimages</a>.<br> \nTanken är att använda samma logotyper till exempel i nyheter, bloggar eller för att illustrera översättningspaketen i wgTransifex.");
\define('_AM_WGTRANSIFEX_MODULEIMAGES_GH_NOTFOUND', 'För att hämta dessa bilder direkt till wgTransifex måste du installera modulen <a href="https://github.com/XoopsModules25x/wggithub" title="wgGithub" target="_blank">wgGithub</a>');
\define('_AM_WGTRANSIFEX_MODULEIMAGES_GH_FOUND', 'Du kan hämta de aktuella modulbilderna direkt från GitHub');
\define('_AM_WGTRANSIFEX_MODULEIMAGES_GH_DLOAD', 'Starta hämtning');
\define('_AM_WGTRANSIFEX_MODULEIMAGE_OVERWRITE', 'Skriv över befintliga bilder? (Nej = hämta endast saknade bilder)');
\define('_AM_WGTRANSIFEX_MODULEIMAGE_IMAGE', 'Lägg till ny bild');
\define('_AM_WGGITHUB_THEREARENT_SETTINGS', 'Det finns inga GitHub-inställningar');
\define('_AM_WGTRANSIFEX_MODULEIMAGE_READGH_SUCCESS', 'Filerna har hämtats från GitHub');
\define('_AM_WGTRANSIFEX_MODULEIMAGE_READGH_ERROR_API', 'Fel vid hämtning av filer från GitHub');
// ---------------- Admin Others ----------------
\define('_AM_WGTRANSIFEX_MAINTAINEDBY', ' underhålls av ');
\define('_AM_WGTRANSIFEX_NO_CURL', 'Denna modul kräver PHP:s curl-funktioner. Aktivera dem, annars fungerar inte hämtningen!');
// ---------------- End ----------------
\define('_AM_WGTRANSIFEX_ABOUT_MAKE_DONATION', 'Donera för att stödja denna modul');
\define('_AM_WGTRANSIFEX_MAINTAINED', '<strong>%s</strong> underhålls av ');
\define('_AM_WGTRANSIFEX_SUPPORT_FORUM', 'Supportforum');
\define('_AM_WGTRANSIFEX_DONATION_AMOUNT', 'Donationsbelopp');
//version 1.1.2
\define('_AM_WGTRANSIFEX_CHECKTX_TRANSLATION_SKIPPED', 'Följande kontroller har hoppats över:');
\define('_AM_WGTRANSIFEX_CHECKTX_PROJECTS_DELETED_1', 'Följande projekt finns inte längre på Transifex:');
\define('_AM_WGTRANSIFEX_CHECKTX_PROJECTS_DELETED_2', 'Ta bort dem, annars kan oväntade fel uppstå!');
\define('_AM_WGTRANSIFEX_READTX_PROJECT_TRANSLATIONS_ALL', 'Hämta alla översättningsfiler för detta projekt');
\define('_AM_WGTRANSIFEX_READTX_TRANSLATIONS_ERROR_SOURCELANG', 'Det valda språket %s (%s) är projektets källspråk och kan därför inte användas för att hämta översättningar!');
\define('_AM_WGTRANSIFEX_TRANSIFEX_INFO_TITLE', 'Viktig information');
\define('_AM_WGTRANSIFEX_TRANSIFEX_INFO_TEXT', 'Eftersom hämtning via Transifex API endast ger de delar som faktiskt är översatta går det inte längre att skapa fullständiga översättningsfiler enbart utifrån denna information.<br>Därför används de engelska originalfilerna som mall, och de översatta delarna ersätts i filen.<br>Det är därför nödvändigt att alla engelska språkfiler i den aktuella XOOPS-installationen är uppdaterade till den senaste versionen, annars kan skadade filer skapas!');
