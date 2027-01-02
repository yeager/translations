# F-Droid Swedish component creation

The documented Weblate component translation-creation endpoint was called
with the Swedish language code for website-posts, website-docs and
website-pages. All three returned HTTP 403 with permission_denied:
the authenticated account cannot add translation files.

The existing full Swedish drafts remain local. No permission settings
were changed. The response files record the results without credentials.
The script requires --submit to request creation.
