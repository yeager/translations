SOURCE: /home/yeager/Dokument/ChatGPT/Github/gimp-startup-work/source/plug-ins/common/file-pdf-load.c
LINES: 225-275

225:       gimp_procedure_add_string_argument (procedure, "password",
226:                                           _("PDF password"),
227:                                           _("The password to decrypt the encrypted PDF file"),
228:                                           NULL,
229:                                           G_PARAM_READWRITE);
230: 
231:       gimp_procedure_add_boolean_argument (procedure, "reverse-order",
232:                                            _("Load in re_verse order"),
233:                                            _("Load PDF pages in reverse order"),
234:                                            FALSE,
235:                                            G_PARAM_READWRITE);
236: 
237:       /* FIXME: this should be a gimp_procedure_add_enum_argument () of type
238:        * GIMP_TYPE_PAGE_SELECTOR_TARGET but it won't work right now (see FIXME
239:        * comment in libgimp/gimpgpparams-body.c:116).
240: 
241:       gimp_procedure_add_enum_argument (procedure, "target",
242:                                         _("Open pages as"),
243:                                         _("Number of pages to load (0 for all)"),
244:                                         GIMP_TYPE_PAGE_SELECTOR_TARGET,
245:                                         GIMP_PAGE_SELECTOR_TARGET_LAYERS,
246:                                         G_PARAM_READWRITE);
247: 
248:        */
249:       gimp_procedure_add_int_aux_argument (procedure, "target",
250:                                            _("Open pages as"),
251:                                            _("Number of pages to load (0 for all)"),
252:                                            GIMP_PAGE_SELECTOR_TARGET_LAYERS, GIMP_PAGE_SELECTOR_TARGET_IMAGES,
253:                                            GIMP_PAGE_SELECTOR_TARGET_LAYERS,
254:                                            G_PARAM_READWRITE);
255: 
256:       /* FIXME: shouldn't the whole selector be considered as one argument
257:        * containing properties "target" and "pages" as a single object?
258:        *
259:        * Or actually should we store pages at all? While it makes sense to store
260:        * some settings generally, not sure that the list of page makes sense
261:        * from one PDF document loaded to another (different) one.
262:        */
263:       gimp_procedure_add_int32_array_argument (procedure, "pages",
264:                                                _("Pages"),
265:                                                _("The pages to load in the expected order"),
266:                                                G_PARAM_READWRITE);
267: 
268:       gimp_procedure_add_boolean_argument (procedure, "antialias",
269:                                            _("Use _Anti-aliasing"),
270:                                            _("Render texts with anti-aliasing"),
271:                                            TRUE,
272:                                            G_PARAM_READWRITE);
273: 
274:       gimp_procedure_add_boolean_argument (procedure, "white-background",
275:                                            _("_Fill transparent areas with white"),
