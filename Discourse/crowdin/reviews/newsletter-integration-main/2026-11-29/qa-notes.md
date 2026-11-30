# QA notes — Newsletter Integration

- HTML anchor and single quotes are preserved exactly: `<a href='%{preferencesUrl}'>…</a>`.
- `%{time_left}` is preserved; its phrase can fit after “Vänta”.
- Inline code examples `us14`, `us19` and `https://listmonk.example.com` remain exact, including backticks.
- URL validation conditions, product names and API identifiers were checked. No emoji added to template-supplied headings.
