# Transifex Swedish review plan

Updated: 2026-12-12  
Goal: review every in-scope Swedish Transifex row without repeating work already evidenced in prior reviews.

## Fixed scope rules

A project is eligible only when both conditions are verified:

1. Daniel has an actual translator/reviewer role or documented contribution to the Transifex project. API visibility by itself is not proof of participation.
2. The project has an official release dated within the previous 24 months (2024-12-12 through 2026-12-12). Record the release date and authoritative source in the inventory.

Respect explicit holds: Python documentation, Shattered Pixel Dungeon, MuseScore handbook, QGIS Documentation, Cataclysm-DDA, Dwarf Fortress, XCF, Stellarium constellations (later), and Stellarium Sky Cultures, Sky-culture descriptions, and Planetary Features. Skip MATE. GNOME projects hosted on Transifex are allowed; projects hosted on gnome.org are out of scope. Do not open upstream issues, pull requests, or reports unless explicitly requested. For translation changes, use the platform API first and the browser only when the API cannot do the required operation.

## One authoritative queue

Maintain a single project/resource ledger in this directory. Before starting a project:

- Refresh the live Transifex project, resource, and Swedish language-stat data.
- Verify participation and the release cutoff.
- Compare resource and source IDs with `yeager/translations`, existing review manifests, local prior work, and TMX records. Match by stable IDs and source hashes, not display names alone.
- Reuse prior row-level evidence when the source ID/hash and reviewed Swedish target still match. A platform `reviewed` flag or a prior export alone is not proof that we manually reviewed a row.
- Put projects with no eligible remaining rows in the completed column; put held, inactive, inaccessible, or role-blocked projects in the corresponding separate column. Do not send them back into the work queue.

Select one project from the top of the verified queue and keep working through all its eligible resources before switching projects. Within a resource, use Transifex appearance order and cover every eligible row. Reorder only for a newly added urgent delta or a user-specified priority, and record why.

## Row review and publishing loop

For each resource, create a current API snapshot and reconcile it against the last reviewed snapshot. For every new or changed row:

1. Inspect source, context, translator note, markup, placeholders, plural forms, and neighboring strings.
2. Search `swedish-tm` and `swedish-foss-terminology`; treat matches as evidence, not automatic answers. Apply `svlang` and `hunspell-sv` to Swedish wording, and `l10n-lint` to catalog structure, markup, placeholders, and formatting. Resolve or explain every finding; never add a name, identifier, or product token to the dictionary merely to silence a finding.
3. Record a keep/change decision for every row in the review manifest. Do not skip lines because they look repeated; deduplicate only when stable IDs/source/context prove they are the same unit.
4. Submit each finished batch through the Transifex API immediately. Read every changed row back. Set `reviewed=true` only when the action is permitted and the row was actually reviewed; record permission failures separately.
5. Update the relevant TMX in `yeager/swedish-tm` and store the review artifacts (snapshot/delta, decisions, API readback, PO/TMX, and QA summary) in `yeager/translations` during the same batch. Reconcile or replace bad prior TM targets when the new review establishes a better translation.

A resource is complete only when every in-scope live row is accounted for as a verified unchanged prior review, a newly reviewed keep/change, or a clearly documented platform/access blocker. Re-fetch the live resource and stats after publishing; confirm there are no unaccounted new IDs, blank targets, or failed readbacks. Then mark that resource and project complete in the ledger and move to the next queued project. Keep the goal open until every eligible project has this evidence.

## Current verified starting point

- The API inventory found 292 visible projects across 76 organizations; Swedish stats were available for 238. These are discovery counts, **not** counts of Daniel's eligible projects. Participation, releases, prior work, and holds still need reconciliation before the queue is treated as authoritative.
- **0 A.D.**: six newly empty privacy-policy rows were translated, reviewed, and read back. Live stats then showed 7,486/7,486 translated and reviewed across 18 resources. This six-row delta is archived in `Transifex/2026-12-12/0ad/` and its TMX is in the root of `yeager/swedish-tm`. This does not claim that the 7,480 pre-existing rows were manually re-reviewed in this delta.
- **Stellarium**: live stats showed 48,395 rows. The only nine blanks are in held resources (six Sky Cultures rows and three Sky-culture descriptions rows). The permitted resources totaled 11,790 rows and had zero blanks or unreviewed rows in the live API stats. Do not revisit the held rows; retain the correction from `insticksprogram` to the preferred `insticksmodul` in the current review record and TM.
- **Nextcloud**: substantial Oct–Nov local review artifacts exist. Do not start a new Nextcloud batch until they have been matched against the current live source IDs and the `yeager/translations` backup to identify only the true live delta.
- Recent live-delta work also exists for Azahar and PCSX-Redux. Reconcile their current IDs against those artifacts before putting either back in the queue.

## Immediate next action

Build and save the authoritative ledger from current API data, checking participation, release date, held scope, prior review coverage, and current remaining rows in that order. Choose the next project only from its eligible, de-duplicated work queue; then complete that project before switching again.
