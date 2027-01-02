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
 * feedback plugin for xoops modules
 *
 * @copyright      module for xoops
 * @license        GPL 2.0 or later
 * @since          1.0
 * @min_xoops      2.5.9
 * @author         XOOPS - Website:<https://xoops.org>
 */
$moduleDirName = \basename(\dirname(__DIR__, 2));
$moduleDirNameUpper = \mb_strtoupper($moduleDirName);
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_FORM_TITLE', 'Skicka återkoppling');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_RECIPIENT', 'Mottagare');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_NAME', 'Namn');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_NAME_PLACEHOLER', 'Ange ditt namn');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_SITE', 'Webbplats');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_SITE_PLACEHOLER', 'Ange din webbplats');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_MAIL', 'E-post');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_MAIL_PLACEHOLER', 'Ange din e-postadress');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_TYPE', 'Typ av återkoppling');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_TYPE_SUGGESTION', 'Förslag');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_TYPE_BUGS', 'Fel');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_TYPE_TESTIMONIAL', 'Omdömen');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_TYPE_FEATURES', 'Funktioner');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_TYPE_OTHERS', 'Övrigt');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_TYPE_CONTENT', 'Återkopplingens innehåll');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_SEND_FOR', 'Återkoppling för modulen ');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_SEND_SUCCESS', 'Återkopplingen har skickats');
\define('CO_' . $moduleDirNameUpper . '_' . 'FB_SEND_ERROR', 'Ett fel inträffade när återkopplingen skickades!');
