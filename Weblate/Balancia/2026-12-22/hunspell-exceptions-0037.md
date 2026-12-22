# Hunspell exceptions — batch 0037

Reviewed flags are not Swedish spelling errors:

- Product, payment-network and brand names kept in the source spelling: Alipay, BANCOMAT, BLIK, Bancontact, Bizum, Girocode, Interac, MobilePay, Monzo, N26, PayID, Revolut, Satispay, TWINT, Tikkie, UPI, Venmo, Vipps, WeChat Pay, Wero, Wise and Zelle.
- Standard and technical names: IBAN, QR-faktura/QR-fakturastandarden; country examples Bahnhofstrasse and Zermatt are proper names.
- `currency`, `example`, `method`, `name` and `names` are runtime interpolation keys and must remain exact. `paypal.me` is a real service domain. `paypal.me-länk` is a Swedish compound with an unchanged brand/domain.
- `betalningskod` is a correctly formed Swedish compound.

No ordinary Swedish misspellings remain in the batch.
