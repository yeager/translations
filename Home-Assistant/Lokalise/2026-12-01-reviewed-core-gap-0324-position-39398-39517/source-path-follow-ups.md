# Källvägar och uppföljningar – batch 0324

Aktuell Core-revision: `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

13 äldre nyckelvägar saknas bokstavligen men mappades till exakt aktuella källor och verifierade live-ägare:

- Template light options `advanced_options::{data::availability,name}` → `additional_options::{data::availability,name}`.
- Template fan config/options `advanced_options::{data::availability,name}` → motsvarande `additional_options`-fält.
- Template vacuum config/options `advanced_options::{data::availability,name}` → motsvarande `additional_options`-fält.
- Template lock config `advanced_options::{data::availability,name}` → motsvarande `additional_options`-fält.
- OpenRouter AI-task `step::user::data::model` → aktuell `step::init::data::model`, som refererar till `common::generic::model`.

Samtliga mappade texter är exakta engelska träffar (`Availability`, `Additional options`, `Model`) via aktuell källreferens; ingen olöst källväg återstår. 77 referensanvändningar har jämförts med 56 unika live-ägare efter ägaruppdateringar.
