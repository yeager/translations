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
// ---------------- Admin Main ----------------
\define('_MI_WGTRANSIFEX_NAME', 'wgTransifex');
\define('_MI_WGTRANSIFEX_DESC', 'Hantera och tillhandahåll språkpaket från Transifex.');
// ---------------- Admin Menu ----------------
\define('_MI_WGTRANSIFEX_ADMENU1', 'Kontrollpanel');
\define('_MI_WGTRANSIFEX_ADMENU2', 'Projekt');
\define('_MI_WGTRANSIFEX_ADMENU3', 'Resurser');
\define('_MI_WGTRANSIFEX_ADMENU4', 'Översättningar');
\define('_MI_WGTRANSIFEX_ADMENU5', 'Paket');
\define('_MI_WGTRANSIFEX_ADMENU6', 'Trasiga paket');
\define('_MI_WGTRANSIFEX_ADMENU7', 'Inställningar');
\define('_MI_WGTRANSIFEX_ADMENU8', 'Språk');
\define('_MI_WGTRANSIFEX_ADMENU9', 'Återkoppling');
\define('_MI_WGTRANSIFEX_ADMENU10', 'Begäranden');
\define('_MI_WGTRANSIFEX_ADMENU11', 'Behörigheter');
\define('_MI_WGTRANSIFEX_ADMENU12', 'Massåtgärder');
\define('_MI_WGTRANSIFEX_ADMENU13', 'Modulbilder');
\define('_MI_WGTRANSIFEX_ABOUT', 'Om');
// ---------------- Admin Nav ----------------
\define('_MI_WGTRANSIFEX_ADMIN_PAGER', 'Sidindelning för administration');
\define('_MI_WGTRANSIFEX_ADMIN_PAGER_DESC', 'Antal poster per sida i administrationsgränssnittet');
// User
\define('_MI_WGTRANSIFEX_USER_PAGER', 'Sidindelning för användare');
\define('_MI_WGTRANSIFEX_USER_PAGER_DESC', 'Antal poster per sida i användargränssnittet');
// Submenu
\define('_MI_WGTRANSIFEX_SMNAME1', 'Alla språkpaket');
\define('_MI_WGTRANSIFEX_SMNAME2', 'Språkpaket: %s');
\define('_MI_WGTRANSIFEX_SMNAME3', 'Visa språklista');
\define('_MI_WGTRANSIFEX_SMNAME4', 'Visa projektlista');
// Blocks
\define('_MI_WGTRANSIFEX_PACKAGES_BLOCK_LAST', 'Block med senaste paketen');
\define('_MI_WGTRANSIFEX_PACKAGES_BLOCK_LAST_DESC', 'Visar de senaste språkpaketen i ett block');
\define('_MI_WGTRANSIFEX_PACKAGES_BLOCK_NEW', 'Block med nya paket');
\define('_MI_WGTRANSIFEX_PACKAGES_BLOCK_NEW_DESC', 'Visar nya språkpaket i ett block');
//\define('_MI_WGTRANSIFEX_PACKAGES_BLOCK_TOP', 'Packages block top');
//\define('_MI_WGTRANSIFEX_PACKAGES_BLOCK_TOP_DESC', 'Packages block top description');
\define('_MI_WGTRANSIFEX_PACKAGES_BLOCK_RANDOM', 'Block med slumpmässiga paket');
\define('_MI_WGTRANSIFEX_PACKAGES_BLOCK_RANDOM_DESC', 'Visar slumpmässigt valda språkpaket i ett block');
// Config
\define('_MI_WGTRANSIFEX_EDITOR_ADMIN', 'Redigerare för administration');
\define('_MI_WGTRANSIFEX_EDITOR_ADMIN_DESC', 'Välj vilken redigerare som ska användas för textområden i administrationsgränssnittet');
\define('_MI_WGTRANSIFEX_EDITOR_USER', 'Redigerare för användare');
\define('_MI_WGTRANSIFEX_EDITOR_USER_DESC', 'Välj vilken redigerare som ska användas för textområden i användargränssnittet');
\define('_MI_WGTRANSIFEX_EDITOR_MAXCHAR', 'Högsta antal tecken i text');
\define('_MI_WGTRANSIFEX_EDITOR_MAXCHAR_DESC', 'Högsta antal tecken som visas från ett textområde eller redigerarfält i administrationsgränssnittet');
\define('_MI_WGTRANSIFEX_SIZE_MB', 'MB');
\define('_MI_WGTRANSIFEX_MAXSIZE_IMAGE', 'Största bildstorlek');
\define('_MI_WGTRANSIFEX_MAXSIZE_IMAGE_DESC', 'Ange största tillåtna filstorlek för uppladdade bilder');
\define('_MI_WGTRANSIFEX_MIMETYPES_IMAGE', 'MIME-typer för bilder');
\define('_MI_WGTRANSIFEX_MIMETYPES_IMAGE_DESC', 'Ange vilka MIME-typer som tillåts för uppladdade bilder');
\define('_MI_WGTRANSIFEX_MAXWIDTH_IMAGE', 'Största bildbredd');
\define('_MI_WGTRANSIFEX_MAXWIDTH_IMAGE_DESC', 'Ange största tillåtna bredd för uppladdade bilder (i bildpunkter)<br>0 innebär att bilderna behåller sin ursprungliga storlek<br>Mindre originalbilder förstoras inte');
\define('_MI_WGTRANSIFEX_MAXHEIGHT_IMAGE', 'Största bildhöjd');
\define('_MI_WGTRANSIFEX_MAXHEIGHT_IMAGE_DESC', 'Ange största tillåtna höjd för uppladdade bilder (i bildpunkter)<br>0 innebär att bilderna behåller sin ursprungliga storlek<br>Mindre originalbilder förstoras inte');
\define('_MI_WGTRANSIFEX_SHOW_TXADMIN', 'Visa Transifex administratörsverktyg');
\define('_MI_WGTRANSIFEX_SHOW_TXADMIN_DESC', 'Visa Transifex administratörsverktyg (aktivera endast om du har administratörsbehörighet i Transifex)');
\define('_MI_WGTRANSIFEX_KEYWORDS', 'Nyckelord');
\define('_MI_WGTRANSIFEX_KEYWORDS_DESC', 'Ange nyckelord här (avgränsade med kommatecken)');
\define('_MI_WGTRANSIFEX_NUMB_COL', 'Antal kolumner');
\define('_MI_WGTRANSIFEX_NUMB_COL_DESC', 'Antal kolumner som ska visas.');
\define('_MI_WGTRANSIFEX_DIVIDEBY', 'Radbrytning efter');
\define('_MI_WGTRANSIFEX_DIVIDEBY_DESC', 'Bryt raden efter angivet antal kolumner.');
\define('_MI_WGTRANSIFEX_TABLE_TYPE', 'Tabelltyp');
\define('_MI_WGTRANSIFEX_TABLE_TYPE_DESC', 'Tabelltypen är en HTML-tabell från Bootstrap.');
\define('_MI_WGTRANSIFEX_PANEL_TYPE', 'Paneltyp');
\define('_MI_WGTRANSIFEX_PANEL_TYPE_DESC', 'Paneltypen är ett HTML-div-element från Bootstrap.');
\define('_MI_WGTRANSIFEX_INDEX_DISPLAY', 'Visningstyp på startsidan');
\define('_MI_WGTRANSIFEX_INDEX_DISPLAY_DESC', 'Ange hur översättningar ska visas på startsidan.');
\define('_MI_WGTRANSIFEX_INDEX_DISPLAY_SINGLE', 'Varje paket som en separat post');
\define('_MI_WGTRANSIFEX_INDEX_DISPLAY_COLLECTION', 'Skapa en samling av alla tillgängliga språkpaket för varje projekt');
\define('_MI_WGTRANSIFEX_DOWNLOAD_TYPE', 'Hämtningsmetod');
\define('_MI_WGTRANSIFEX_DOWNLOAD_TYPE_DESC', 'Ange hur paketen ska hämtas');
\define('_MI_WGTRANSIFEX_DOWNLOAD_TYPE_FPASSTHRU', 'Använd funktionen fpassthru');
\define('_MI_WGTRANSIFEX_DOWNLOAD_TYPE_REDIRECT', 'Använd funktionen redirect (om fpassthru inte fungerar)');
\define('_MI_WGTRANSIFEX_IDPAYPAL', 'PayPal-ID');
\define('_MI_WGTRANSIFEX_IDPAYPAL_DESC', 'Ange ditt PayPal-ID för donationer här.');
\define('_MI_WGTRANSIFEX_ADVERTISE', 'Annonskod');
\define('_MI_WGTRANSIFEX_ADVERTISE_DESC', 'Ange annonskoden här');
\define('_MI_WGTRANSIFEX_MAINTAINEDBY', 'Underhålls av');
\define('_MI_WGTRANSIFEX_MAINTAINEDBY_DESC', 'Ange URL till en supportwebbplats eller gemenskap');
\define('_MI_WGTRANSIFEX_BOOKMARKS', 'Sociala bokmärken');
\define('_MI_WGTRANSIFEX_BOOKMARKS_DESC', 'Visa sociala bokmärken på detaljsidan');
\define('_MI_WGTRANSIFEX_FACEBOOK_COMMENTS', 'Facebook-kommentarer');
\define('_MI_WGTRANSIFEX_FACEBOOK_COMMENTS_DESC', 'Tillåt Facebook-kommentarer på detaljsidan');
\define('_MI_WGTRANSIFEX_DISQUS_COMMENTS', 'Disqus-kommentarer');
\define('_MI_WGTRANSIFEX_DISQUS_COMMENTS_DESC', 'Tillåt Disqus-kommentarer på detaljsidan');
\define('_MI_WGTRANSIFEX_GROUPS_REQUEST', 'Grupper för begäranden');
\define('_MI_WGTRANSIFEX_GROUPS_REQUEST_DESC', 'Ange vilka grupper som får skicka begäranden om språkpaket');
\define('_MI_WGTRANSIFEX_BULKACTIONS', 'Visa massåtgärder');
\define('_MI_WGTRANSIFEX_BULKACTIONS_DESC', 'Visa fliken med massåtgärder');
// Global notifications
\define('_MI_WGTRANSIFEX_NOTIFY_GLOBAL', 'Global avisering');
\define('_MI_WGTRANSIFEX_NOTIFY_PACKAGE', 'Paketavisering');
\define('_MI_WGTRANSIFEX_NOTIFY_PACKAGE_ADMIN', 'Paketavisering (administratör)');
\define('_MI_WGTRANSIFEX_NOTIFY_REQUEST_ADMIN', 'Avisering om begäran (administratör)');
\define('_MI_WGTRANSIFEX_NOTIFY_PACKAGE_NEW', 'Nytt språkpaket');
\define('_MI_WGTRANSIFEX_NOTIFY_PACKAGE_NEW_CAPTION', 'Avisera mig om nya språkpaket');
\define('_MI_WGTRANSIFEX_NOTIFY_PACKAGE_NEW_SUBJECT', 'Avisering om nytt språkpaket');
\define('_MI_WGTRANSIFEX_NOTIFY_PACKAGE_BROKEN', 'Trasigt språkpaket');
\define('_MI_WGTRANSIFEX_NOTIFY_PACKAGE_BROKEN_CAPTION', 'Avisera mig om trasiga språkpaket');
\define('_MI_WGTRANSIFEX_NOTIFY_PACKAGE_BROKEN_SUBJECT', 'Avisering om trasigt språkpaket');
\define('_MI_WGTRANSIFEX_NOTIFY_REQUEST_NEW', 'Ny begäran om språkpaket');
\define('_MI_WGTRANSIFEX_NOTIFY_REQUEST_NEW_CAPTION', 'Avisera mig om nya begäranden om språkpaket');
\define('_MI_WGTRANSIFEX_NOTIFY_REQUEST_NEW_SUBJECT', 'Avisering om ny begäran om språkpaket');
// ---------------- End ----------------
