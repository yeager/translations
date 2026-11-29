SOURCE: /home/yeager/Dokument/ChatGPT/Github/gimp-startup-work/source/plug-ins/common/file-ps.c
LINES: 410-455

410:                                           _("_Pages"),
411:                                           _("Pages to load (e.g.: 1,3,5-7)"),
412:                                           "1",
413:                                           GIMP_PARAM_READWRITE);
414: 
415:       gimp_procedure_add_choice_argument (procedure, "coloring",
416:                                           _("Colorin_g"),
417:                                           _("Import color format"),
418:                                           gimp_choice_new_with_values ("bw",        4, _("B/W"),        NULL,
419:                                                                        "grayscale", 5, _("Gray"),       NULL,
420:                                                                        "rgb",       6, _("Color"),      NULL,
421:                                                                        "automatic", 7, _("Automatic"),  NULL,
422:                                                                        NULL),
423:                                           "rgb", G_PARAM_READWRITE);
424: 
425:       gimp_procedure_add_choice_argument (procedure, "text-alpha-bits",
426:                                           _("Te_xt anti-aliasing"),
427:                                           _("Text anti-aliasing strength"),
428:                                           gimp_choice_new_with_values ("none",   1, _("None"),   NULL,
429:                                                                        "weak",   2, _("Weak"),   NULL,
430:                                                                        "strong", 4, _("Strong"), NULL,
431:                                                                        NULL),
432:                                           "none", G_PARAM_READWRITE);
433: 
434:       gimp_procedure_add_choice_argument (procedure, "graphic-alpha-bits",
435:                                           _("Gra_phic anti-aliasing"),
436:                                           _("Graphic anti-aliasing strength"),
437:                                           gimp_choice_new_with_values ("none",   1, _("None"),   NULL,
438:                                                                        "weak",   2, _("Weak"),   NULL,
439:                                                                        "strong", 4, _("Strong"), NULL,
440:                                                                        NULL),
441:                                           "none", G_PARAM_READWRITE);
442:     }
443:   else if (! strcmp (name, LOAD_PS_THUMB_PROC))
444:     {
445:       procedure = gimp_thumbnail_procedure_new (plug_in, name,
446:                                                 GIMP_PDB_PROC_TYPE_PLUGIN,
447:                                                 ps_load_thumb, NULL, NULL);
448: 
449:       gimp_procedure_set_documentation (procedure,
450:                                         _("Loads a small preview from a "
451:                                           "PostScript or PDF document"),
452:                                         NULL, name);
453:       gimp_procedure_set_attribution (procedure,
454:                                       "Peter Kirchgessner <peter@kirchgessner.net>",
455:                                       "Peter Kirchgessner",
