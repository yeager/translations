# Home Assistant Core – Bambu Lab-granskning 2026-12-22

## Omfattning och resultat

88 tomma svenska mål i Lokalise för Bambu Lab-integrationen granskades och skrevs. Varje nyckel kontrollerades live mot key ID, exakt engelsk källtext och svensk translation ID före skrivning. Alla 88 översättningar lästes tillbaka från Lokalise efter API-skrivning.

- l10n-lint: 0 fel och 0 varningar.
- msgfmt --check --check-format: godkänd.
- svlang skrivregler: inga fynd; svlang svengelska: inga fynd; svlang consistency: konsekvent.
- Platshållare: {slot} bevarad exakt; inga andra platshållare.
- swedish-tm: inga exakta källmatchningar i kanonisk HA Core-TM.
- swedish-foss-terminology: ”Bed” → ”bädd”, ”Calibration” → ”kalibrering” och ”Extrusion” → ”extrudering” kontrollerades; övriga produkt-/3D-skrivartermer hanteras kontextuellt.
- Hunspell-sv flaggade produkt- och tekniktermer (bland annat BirdsEye, Lidar, AMS, hotend, G-code) och det tekniska verbet ”extruderar”; inga stavfel i allmän svensk text hittades.
- Inga nyckelreferenser finns i källtexterna.

Lokaliseringskälla och livevärden hämtades från Lokalise 2026-12-22. Den lokala HA Core-källkodssnapshoten i arbetsytan är äldre än dessa Bambu Lab-statusnycklar och innehåller inte deras aktuella källvägar. Därför baseras denna batch på nyckelkontexten och den engelska texten i Lokalise, och ingen äldre commit anges som verifierad källa.

## Granskade och verifierade strängar

| Lokalise key | English source | Swedish | API readback |
|---|---|---|---|
| `component::bambu_lab::device::external_spool::name` | External spool | Extern spole | verified |
| `component::bambu_lab::device::left_external_spool::name` | Left external spool | Vänster extern spole | verified |
| `component::bambu_lab::device::right_external_spool::name` | Right external spool | Höger extern spole | verified |
| `component::bambu_lab::entity::binary_sensor::external_spool_loaded::name` | Loaded | Laddad | verified |
| `component::bambu_lab::entity::sensor::external_spool::state::empty` | Empty | Tom | verified |
| `component::bambu_lab::entity::sensor::external_spool::state_attributes::color::name` | Color | Färg | verified |
| `component::bambu_lab::entity::binary_sensor::single_slot_loaded::name` | Slot loaded | Fack laddat | verified |
| `component::bambu_lab::entity::binary_sensor::slot_loaded::name` | Slot {slot} loaded | Fack {slot} laddat | verified |
| `component::bambu_lab::entity::sensor::current_stage::name` | Current stage | Aktuellt steg | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::absolute_accuracy_calibration` | Calibrating absolute accuracy | Kalibrerar absolut noggrannhet | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::active_arc_fitting` | Active arc fitting | Aktiv båganpassning | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::auto_bed_leveling` | Leveling bed | Nivåjusterar bädden | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::bed_level_high_temperature` | Leveling bed at high temperature | Nivåjusterar bädden vid hög temperatur | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::bed_level_phase_1` | Leveling bed, phase 1 | Nivåjusterar bädden, fas 1 | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::bed_level_phase_2` | Leveling bed, phase 2 | Nivåjusterar bädden, fas 2 | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::build_plate_alignment_detection` | Detecting build plate alignment | Identifierar byggplattans inriktning | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrate_birdeye_camera` | Calibrating BirdsEye camera | Kalibrerar BirdsEye-kameran | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrate_nozzle_offset` | Calibrating nozzle offset | Kalibrerar munstyckets offset | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrating_blade_holder_position` | Calibrating blade holder position | Kalibrerar knivhållarens position | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrating_camera_offset` | Calibrating camera offset | Kalibrerar kamerans offset | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrating_cutter_model_offset` | Calibrating cutting module offset | Kalibrerar skärmodulens offset | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrating_detection_nozzle_clumping` | Calibrating nozzle clumping detection | Kalibrerar detektering av klumpbildning vid munstycket | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrating_extrusion` | Calibrating extrusion | Kalibrerar extrudering | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrating_extrusion_flow` | Calibrating extrusion flow | Kalibrerar extruderingsflöde | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrating_live_view_camera` | Calibrating live view camera | Kalibrerar kameran för direktvisning | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrating_micro_lidar` | Calibrating Micro Lidar | Kalibrerar Micro Lidar | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::calibrating_motor_noise` | Calibrating motor noise | Kalibrerar motorljud | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::changing_filament` | Changing filament | Byter filament | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::check_absolute_accuracy_after_calibration` | Checking absolute accuracy after calibration | Kontrollerar absolut noggrannhet efter kalibrering | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::check_absolute_accuracy_before_calibration` | Checking absolute accuracy before calibration | Kontrollerar absolut noggrannhet före kalibrering | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::check_birdeye_camera_position` | Checking BirdsEye camera position | Kontrollerar BirdsEye-kamerans position | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::check_door_and_cover` | Checking door and cover | Kontrollerar lucka och kåpa | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::check_material` | Checking material | Kontrollerar material | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::check_material_position` | Checking material position | Kontrollerar materialets position | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::check_platform` | Checking platform | Kontrollerar plattformen | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::check_quick_release` | Checking quick release | Kontrollerar snabbfästet | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::checking_extruder_temperature` | Checking extruder temperature | Kontrollerar extrudertemperaturen | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::cleaning_nozzle_tip` | Cleaning nozzle tip | Rengör munstyckets spets | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::cooling_chamber` | Cooling chamber | Kyler kammaren | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::cooling_nozzle` | Cooling nozzle | Kyler munstycket | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::filament_loading` | Loading filament | Laddar filament | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::filament_unloading` | Unloading filament | Matar ut filament | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::heatbed_cooling` | Cooling bed | Kyler bädden | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::heatbed_preheating` | Preheating bed | Förvärmer bädden | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::heatbed_stabilizing` | Stabilizing bed temperature | Stabiliserar bäddens temperatur | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::heatbed_surface_foreign_object_detection` | Detecting foreign objects on bed | Identifierar främmande föremål på bädden | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::heatbed_underside_foreign_object_detection` | Detecting foreign objects under bed | Identifierar främmande föremål under bädden | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::heating_chamber` | Heating chamber | Värmer kammaren | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::heating_hotend` | Heating hotend | Värmer hotend | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::homing_blade_holder` | Homing blade holder | Kör knivhållaren till referenspositionen | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::homing_toolhead` | Homing toolhead | Kör verktygshuvudet till referenspositionen | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::hotend_pick_place_test` | Testing hotend pick and place | Testar hotendens upptagning och placering | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::hotend_type_detection` | Detecting hotend type | Identifierar hotendtyp | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::identifying_build_plate_type` | Identifying build plate type | Identifierar byggplattetyp | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::idle` | Idle | Inaktiv | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::inspecting_first_layer` | Inspecting first layer | Inspekterar första lagret | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::laser_calibration` | Calibrating laser | Kalibrerar lasern | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::m400_pause` | Paused by M400 command | Pausad av M400-kommandot | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::measuring_rotary_attachment` | Measuring rotary attachment | Mäter roterande tillbehör | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::measuring_surface` | Measuring surface | Mäter ytan | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::motor_noise_showoff` | Motor noise showoff | Demonstrerar motorljud | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::moving_toolhead_above_purge_chute` | Moving toolhead above purge chute | Flyttar verktygshuvudet ovanför rensrännan | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::moving_toolhead_to_center_of_heatbed` | Moving toolhead to center of bed | Flyttar verktygshuvudet till mitten av bädden | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_ams_lost` | Paused: AMS lost | Pausad: AMS tappade anslutningen | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_chamber_temperature_control_error` | Paused: chamber temperature control error | Pausad: fel i kammarens temperaturreglering | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_cutter_error` | Paused: cutter error | Pausad: fel på skäraren | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_filament_runout` | Paused: filament runout | Pausad: filamentet tog slut | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_first_layer_error` | Paused: first layer error | Pausad: fel på första lagret | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_front_cover_falling` | Paused: front cover fell off | Pausad: frontkåpan lossnade | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_heat_bed_temperature_malfunction` | Paused: bed temperature malfunction | Pausad: fel på bäddens temperatur | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_low_fan_speed_heat_break` | Paused: heat break fan too slow | Pausad: fläkten för värmebrytaren går för långsamt | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_nozzle_clog` | Paused: nozzle clog | Pausad: munstycket är igensatt | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_nozzle_filament_covered_detected` | Paused: nozzle covered with filament | Pausad: munstycket är täckt av filament | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_nozzle_temperature_malfunction` | Paused: nozzle temperature malfunction | Pausad: fel på munstyckets temperatur | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_skipped_step` | Paused: skipped step | Pausad: ett steg hoppades över | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_user` | Paused by user | Pausad av användaren | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::paused_user_gcode` | Paused by G-code | Pausad av G-kod | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::pre_extrusion_before_printing` | Pre-extruding before printing | Extruderar före utskrift | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::preparing_ams` | Preparing AMS | Förbereder AMS | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::preparing_hotend` | Preparing hotend | Förbereder hotend | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::print_calibration_lines` | Printing calibration lines | Skriver ut kalibreringslinjer | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::printing` | Printing | Skriver ut | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::purifying_chamber_air` | Purifying chamber air | Renar luften i kammaren | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::scanning_bed_surface` | Scanning bed surface | Skannar bäddens yta | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::sweeping_xy_mech_mode` | Calibrating vibration compensation | Kalibrerar vibrationskompensering | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::thermal_preconditioning` | Thermal preconditioning | Termisk förkonditionering | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::waiting_chamber_temperature_equalize` | Waiting for chamber temperature to equalize | Väntar på att kammartemperaturen ska jämnas ut | verified |
| `component::bambu_lab::entity::sensor::current_stage::state::waiting_for_heatbed_temperature` | Waiting for bed temperature | Väntar på bäddtemperaturen | verified |
