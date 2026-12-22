# Translation-memory audit — ScummVM Swedish, 2026-12-22

The local `swedish-tm` was treated as a candidate source only. Exact candidates found for this work were:

- `Exit game` → `Avsluta spel`: accepted after context review.
- `Launch` → `Starta`: rejected as insufficiently specific. ScummVM's Ultima command context includes launching/landing a ship, so the reviewed UI text is `Starta/landa`.

Other game commands were checked against their ScummVM/Ultima context. In particular, `Hyper` was rendered `Hypersprång`, `Hyperjump` as `Hyperhopp`, and `Offer` as `Erbjud` (offer gold). No uncertain TM match was accepted automatically.
