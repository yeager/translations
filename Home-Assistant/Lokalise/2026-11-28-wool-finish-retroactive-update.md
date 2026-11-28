# Home Assistant Core – Ullfinish rättad retroaktivt

Boschs svenska torkprogramguide använder namnet **Ullfinish**. Det engelska programmet gör maskintvättbar ull fluffigare men torkar den inte; därför är “Efterbehandling av ull” en missvisande benämning. Källrevision: `1d07105b760c73093145526a51758938e87cc658`.

| Key ID | Fullständig nyckel | Före | Efter |
|---:|---|---|---|
| 908724315 | `component::home_connect::entity::select::active_program::state::laundry_care_dryer_program_wool_finish` | Efterbehandling av ull | Ullfinish |
| 908724400 | `component::home_connect::entity::select::selected_program::state::laundry_care_dryer_program_wool_finish` | Efterbehandling av ull | Ullfinish |

Den gemensamma referensnyckeln `component::home_connect::selector::programs::options::laundry_care_dryer_program_wool_finish` (key ID `908724485`) ändrades också från Efterbehandling av ull till Ullfinish. Alla tre måltexter sparades och återlästes via API. Nästa köpost: `908724391`.
