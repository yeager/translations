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
 * Wfdownloads module
 *
 * @copyright       XOOPS Project (https://xoops.org)
 * @license         GNU GPL 2 or later (http://www.gnu.org/licenses/gpl-2.0.html)
 * @since           3.23
 * @author          Xoops Development Team
 */
$moduleDirName = \basename(\dirname(__DIR__, 2));
$moduleDirNameUpper = \mb_strtoupper($moduleDirName);
\define('CO_' . $moduleDirNameUpper . '_GDLIBSTATUS', 'Stöd för GD-biblioteket: ');
\define('CO_' . $moduleDirNameUpper . '_GDLIBVERSION', 'GD-bibliotekets version: ');
\define('CO_' . $moduleDirNameUpper . '_GDOFF', '<span style=\'font-weight: bold;\'>Inaktiverat</span> (inga miniatyrbilder tillgängliga)');
\define('CO_' . $moduleDirNameUpper . '_GDON', '<span style=\'font-weight: bold;\'>Aktiverat</span> (miniatyrbilder tillgängliga)');
\define('CO_' . $moduleDirNameUpper . '_IMAGEINFO', 'Serverstatus');
\define('CO_' . $moduleDirNameUpper . '_MAXPOSTSIZE', 'Största tillåtna POST-storlek (direktivet post_max_size i php.ini): ');
\define('CO_' . $moduleDirNameUpper . '_MAXUPLOADSIZE', 'Största tillåtna uppladdningsstorlek (direktivet upload_max_filesize i php.ini): ');
\define('CO_' . $moduleDirNameUpper . '_MEMORYLIMIT', 'Minnesgräns (direktivet memory_limit i php.ini): ');
\define('CO_' . $moduleDirNameUpper . '_METAVERSION', '<span style=\'font-weight: bold;\'>Metaversion för hämtningar:</span> ');
\define('CO_' . $moduleDirNameUpper . '_OFF', '<span style=\'font-weight: bold;\'>AV</span>');
\define('CO_' . $moduleDirNameUpper . '_ON', '<span style=\'font-weight: bold;\'>PÅ</span>');
\define('CO_' . $moduleDirNameUpper . '_SERVERPATH', 'Serversökväg till XOOPS rotkatalog: ');
\define('CO_' . $moduleDirNameUpper . '_SERVERUPLOADSTATUS', 'Status för uppladdningar på servern: ');
\define('CO_' . $moduleDirNameUpper . '_SPHPINI', '<span style=\'font-weight: bold;\'>Information hämtad från PHP:s ini-fil:</span>');
\define('CO_' . $moduleDirNameUpper . '_UPLOADPATHDSC', 'Obs! Uppladdningssökvägen *MÅSTE* innehålla den fullständiga serversökvägen till uppladdningsmappen.');
\define('CO_' . $moduleDirNameUpper . '_PRINT', '<span style=\'font-weight: bold;\'>Skriv ut</span>');
\define('CO_' . $moduleDirNameUpper . '_PDF', '<span style=\'font-weight: bold;\'>Skapa PDF</span>');
\define('CO_' . $moduleDirNameUpper . '_UPGRADEFAILED0', 'Uppdateringen misslyckades – det gick inte att byta namn på fältet \'%s\'');
\define('CO_' . $moduleDirNameUpper . '_UPGRADEFAILED1', 'Uppdateringen misslyckades – det gick inte att lägga till nya fält');
\define('CO_' . $moduleDirNameUpper . '_UPGRADEFAILED2', 'Uppdateringen misslyckades – det gick inte att byta namn på tabellen \'%s\'');
\define('CO_' . $moduleDirNameUpper . '_ERROR_COLUMN', 'Det gick inte att skapa kolumnen i databasen: %s');
\define('CO_' . $moduleDirNameUpper . '_ERROR_BAD_XOOPS', 'Denna modul kräver XOOPS %s+ (%s är installerad)');
\define('CO_' . $moduleDirNameUpper . '_ERROR_BAD_PHP', 'Denna modul kräver PHP version %s+ (%s är installerad)');
\define('CO_' . $moduleDirNameUpper . '_ERROR_TAG_REMOVAL', 'Det gick inte att ta bort taggar från modulen Tag');
\define('CO_' . $moduleDirNameUpper . '_FOLDERS_DELETED_OK', 'Uppladdningsmapparna har tagits bort');
// Error Msgs
\define('CO_' . $moduleDirNameUpper . '_ERROR_BAD_DEL_PATH', 'Det gick inte att ta bort katalogen %s');
\define('CO_' . $moduleDirNameUpper . '_ERROR_BAD_REMOVE', 'Det gick inte att ta bort %s');
\define('CO_' . $moduleDirNameUpper . '_ERROR_NO_PLUGIN', 'Det gick inte att läsa in insticksmodulen');
//Help
\define('CO_' . $moduleDirNameUpper . '_DIRNAME', \basename(\dirname(__DIR__, 2)));
\define('CO_' . $moduleDirNameUpper . '_HELP_HEADER', __DIR__ . '/help/helpheader.tpl');
\define('CO_' . $moduleDirNameUpper . '_BACK_2_ADMIN', 'Tillbaka till administrationen för ');
\define('CO_' . $moduleDirNameUpper . '_OVERVIEW', 'Översikt');
//\define('CO_' . $moduleDirNameUpper . '_HELP_DIR', __DIR__);
//help multi-page
\define('CO_' . $moduleDirNameUpper . '_DISCLAIMER', 'Ansvarsfriskrivning');
\define('CO_' . $moduleDirNameUpper . '_LICENSE', 'Licens');
\define('CO_' . $moduleDirNameUpper . '_SUPPORT', 'Support');
//Sample Data
\define('CO_' . $moduleDirNameUpper . '_' . 'ADD_SAMPLEDATA', 'Importera exempeldata (tar bort ALLA nuvarande data)');
\define('CO_' . $moduleDirNameUpper . '_' . 'SAMPLEDATA_SUCCESS', 'Exempeldata har laddats upp');
\define('CO_' . $moduleDirNameUpper . '_' . 'SAVE_SAMPLEDATA', 'Exportera tabeller till YAML');
\define('CO_' . $moduleDirNameUpper . '_' . 'SHOW_SAMPLE_BUTTON', 'Visa knapp för exempeldata?');
\define('CO_' . $moduleDirNameUpper . '_' . 'SHOW_SAMPLE_BUTTON_DESC', 'Om ja visas knappen ”Lägg till exempeldata” för administratören. Standardvärdet vid första installationen är Ja.');
\define('CO_' . $moduleDirNameUpper . '_' . 'EXPORT_SCHEMA', 'Exportera databasschema till YAML');
\define('CO_' . $moduleDirNameUpper . '_' . 'EXPORT_SCHEMA_SUCCESS', 'Databasschemat har exporterats till YAML');
\define('CO_' . $moduleDirNameUpper . '_' . 'EXPORT_SCHEMA_ERROR', 'FEL: Det gick inte att exportera databasschemat till YAML');
\define('CO_' . $moduleDirNameUpper . '_' . 'ADD_SAMPLEDATA_OK', 'Vill du verkligen importera exempeldata? (Det tar bort ALLA nuvarande data)');
\define('CO_' . $moduleDirNameUpper . '_' . 'HIDE_SAMPLEDATA_BUTTONS', 'Dölj importknapparna');
\define('CO_' . $moduleDirNameUpper . '_' . 'SHOW_SAMPLEDATA_BUTTONS', 'Visa importknapparna');
\define('CO_' . $moduleDirNameUpper . '_' . 'CONFIRM', 'Bekräfta');
//letter choice
\define('CO_' . $moduleDirNameUpper . '_' . 'BROWSETOTOPIC', '<span style=\'font-weight: bold;\'>Bläddra bland poster i alfabetisk ordning</span>');
\define('CO_' . $moduleDirNameUpper . '_' . 'OTHER', 'Övrigt');
\define('CO_' . $moduleDirNameUpper . '_' . 'ALL', 'Alla');
// block defines
\define('CO_' . $moduleDirNameUpper . '_' . 'ACCESSRIGHTS', 'Åtkomsträttigheter');
\define('CO_' . $moduleDirNameUpper . '_' . 'ACTION', 'Åtgärd');
\define('CO_' . $moduleDirNameUpper . '_' . 'ACTIVERIGHTS', 'Aktiva rättigheter');
\define('CO_' . $moduleDirNameUpper . '_' . 'BADMIN', 'Blockadministration');
\define('CO_' . $moduleDirNameUpper . '_' . 'BLKDESC', 'Beskrivning');
\define('CO_' . $moduleDirNameUpper . '_' . 'CBCENTER', 'Mitten av mittområdet');
\define('CO_' . $moduleDirNameUpper . '_' . 'CBLEFT', 'Vänster i mittområdet');
\define('CO_' . $moduleDirNameUpper . '_' . 'CBRIGHT', 'Höger i mittområdet');
\define('CO_' . $moduleDirNameUpper . '_' . 'SBLEFT', 'Vänster');
\define('CO_' . $moduleDirNameUpper . '_' . 'SBRIGHT', 'Höger');
\define('CO_' . $moduleDirNameUpper . '_' . 'SIDE', 'Justering');
\define('CO_' . $moduleDirNameUpper . '_' . 'TITLE', 'Titel');
\define('CO_' . $moduleDirNameUpper . '_' . 'VISIBLE', 'Synligt');
\define('CO_' . $moduleDirNameUpper . '_' . 'VISIBLEIN', 'Synligt i');
\define('CO_' . $moduleDirNameUpper . '_' . 'WEIGHT', 'Vikt');
\define('CO_' . $moduleDirNameUpper . '_' . 'PERMISSIONS', 'Behörigheter');
\define('CO_' . $moduleDirNameUpper . '_' . 'BLOCKS', 'Blockadministration');
\define('CO_' . $moduleDirNameUpper . '_' . 'BLOCKS_DESC', 'Administration av block och grupper');
\define('CO_' . $moduleDirNameUpper . '_' . 'BLOCKS_MANAGMENT', 'Hantera');
\define('CO_' . $moduleDirNameUpper . '_' . 'BLOCKS_ADDBLOCK', 'Lägg till ett nytt block');
\define('CO_' . $moduleDirNameUpper . '_' . 'BLOCKS_EDITBLOCK', 'Redigera ett block');
\define('CO_' . $moduleDirNameUpper . '_' . 'BLOCKS_CLONEBLOCK', 'Klona ett block');
//myblocksadmin
\define('CO_' . $moduleDirNameUpper . '_' . 'AGDS', 'Administratörsgrupper');
\define('CO_' . $moduleDirNameUpper . '_' . 'BCACHETIME', 'Cachetid');
\define('CO_' . $moduleDirNameUpper . '_' . 'BLOCKS_ADMIN', 'Blockadministration');
//Template Admin
\define('CO_' . $moduleDirNameUpper . '_' . 'TPLSETS', 'Mallhantering');
\define('CO_' . $moduleDirNameUpper . '_' . 'GENERATE', 'Generera');
\define('CO_' . $moduleDirNameUpper . '_' . 'FILENAME', 'Filnamn');
//Menu
\define('CO_' . $moduleDirNameUpper . '_' . 'ADMENU_MIGRATE', 'Migrera');
\define('CO_' . $moduleDirNameUpper . '_' . 'FOLDER_YES', 'Mappen ”%s” finns');
\define('CO_' . $moduleDirNameUpper . '_' . 'FOLDER_NO', 'Mappen ”%s” finns inte. Skapa den angivna mappen med CHMOD 777.');
\define('CO_' . $moduleDirNameUpper . '_' . 'SHOW_DEV_TOOLS', 'Visa knapp för utvecklingsverktyg?');
\define('CO_' . $moduleDirNameUpper . '_' . 'SHOW_DEV_TOOLS_DESC', 'Om ja visas fliken ”Migrera” och andra utvecklingsverktyg för administratören.');
\define('CO_' . $moduleDirNameUpper . '_' . 'ADMENU_FEEDBACK', 'Återkoppling');
//Latest Version Check
\define('CO_' . $moduleDirNameUpper . '_' . 'NEW_VERSION', 'Ny version: ');
//DirectoryChecker
\define('CO_' . $moduleDirNameUpper . '_' . 'AVAILABLE', '<span style=\'color: green;\'>Tillgänglig</span>');
\define('CO_' . $moduleDirNameUpper . '_' . 'NOTAVAILABLE', '<span style=\'color: red;\'>Inte tillgänglig</span>');
\define('CO_' . $moduleDirNameUpper . '_' . 'NOTWRITABLE', '<span style=\'color: red;\'>Ska ha behörighet ( %d ), men har ( %d )</span>');
\define('CO_' . $moduleDirNameUpper . '_' . 'CREATETHEDIR', 'Skapa den');
\define('CO_' . $moduleDirNameUpper . '_' . 'SETMPERM', 'Ange behörigheten');
\define('CO_' . $moduleDirNameUpper . '_' . 'DIRCREATED', 'Katalogen har skapats');
\define('CO_' . $moduleDirNameUpper . '_' . 'DIRNOTCREATED', 'Det går inte att skapa katalogen');
\define('CO_' . $moduleDirNameUpper . '_' . 'PERMSET', 'Behörigheten har angetts');
\define('CO_' . $moduleDirNameUpper . '_' . 'PERMNOTSET', 'Det går inte att ange behörigheten');
//FileChecker
//\define('CO_' . $moduleDirNameUpper . '_' . 'AVAILABLE', "<span style='color: green;'>Available</span>");
//\define('CO_' . $moduleDirNameUpper . '_' . 'NOTAVAILABLE', "<span style='color: red;'>Not available</span>");
//\define('CO_' . $moduleDirNameUpper . '_' . 'NOTWRITABLE', "<span style='color: red;'>Should have permission ( %d ), but it has ( %d )</span>");
//\define('CO_' . $moduleDirNameUpper . '_' . 'COPYTHEFILE', 'Copy it');
//\define('CO_' . $moduleDirNameUpper . '_' . 'CREATETHEFILE', 'Create it');
//\define('CO_' . $moduleDirNameUpper . '_' . 'SETMPERM', 'Set the permission');
\define('CO_' . $moduleDirNameUpper . '_' . 'FILECOPIED', 'Filen har kopierats');
\define('CO_' . $moduleDirNameUpper . '_' . 'FILENOTCOPIED', 'Det går inte att kopiera filen');
//\define('CO_' . $moduleDirNameUpper . '_' . 'PERMSET', 'The permission has been set');
//\define('CO_' . $moduleDirNameUpper . '_' . 'PERMNOTSET', 'The permission cannot be set');
//image config
\define('CO_' . $moduleDirNameUpper . '_' . 'IMAGE_WIDTH', 'Bildens visningsbredd');
\define('CO_' . $moduleDirNameUpper . '_' . 'IMAGE_WIDTH_DSC', 'Visningsbredd för bilden');
\define('CO_' . $moduleDirNameUpper . '_' . 'IMAGE_HEIGHT', 'Bildens visningshöjd');
\define('CO_' . $moduleDirNameUpper . '_' . 'IMAGE_HEIGHT_DSC', 'Visningshöjd för bilden');
\define('CO_' . $moduleDirNameUpper . '_' . 'IMAGE_CONFIG', '<span style="color: #FF0000; font-size: Small;  font-weight: bold;">--- EXTERN bildkonfiguration ---</span> ');
\define('CO_' . $moduleDirNameUpper . '_' . 'IMAGE_CONFIG_DSC', '');
\define('CO_' . $moduleDirNameUpper . '_' . 'IMAGE_UPLOAD_PATH', 'Sökväg för bilduppladdning');
\define('CO_' . $moduleDirNameUpper . '_' . 'IMAGE_UPLOAD_PATH_DSC', 'Sökväg för att ladda upp bilder');
//Preferences
\define('CO_' . $moduleDirNameUpper . '_' . 'TRUNCATE_LENGTH', 'Antal tecken som långa textfält ska kortas till');
\define('CO_' . $moduleDirNameUpper . '_' . 'TRUNCATE_LENGTH_DESC', 'Ange högsta antal tecken för att korta långa textfält');
//Module Stats
\define('CO_' . $moduleDirNameUpper . '_' . 'STATS_SUMMARY', 'Modulstatistik');
\define('CO_' . $moduleDirNameUpper . '_' . 'TOTAL_CATEGORIES', 'Kategorier:');
\define('CO_' . $moduleDirNameUpper . '_' . 'TOTAL_ITEMS', 'Poster');
\define('CO_' . $moduleDirNameUpper . '_' . 'TOTAL_OFFLINE', 'Offline');
\define('CO_' . $moduleDirNameUpper . '_' . 'TOTAL_PUBLISHED', 'Publicerade');
\define('CO_' . $moduleDirNameUpper . '_' . 'TOTAL_REJECTED', 'Avvisade');
\define('CO_' . $moduleDirNameUpper . '_' . 'TOTAL_SUBMITTED', 'Inskickade');
//Xoops form Delete
\define('CO_' . $moduleDirNameUpper . '_DELETE_CONFIRM', 'Bekräfta borttagning');
\define('CO_' . $moduleDirNameUpper . '_DELETE_LABEL', 'Vill du verkligen ta bort:');
