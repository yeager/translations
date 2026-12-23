# Kodi Weblate API blocker — 2026-12-23

Unauthenticated GET to the Boom3 component statistics endpoint returned HTTP 429. The server response stated that access would be available in approximately 82,320 seconds. Authenticated access was not attempted because the locally stored Kodi token had previously been exposed to an unrelated API and needs rotation.

The current browser page for Boom3 showed 287 source strings and 49 source check flags; the Swedish row showed 250 translated out of 282 and 14 checks. This differs from the archived preflight (282 source strings), so the archived delta must not be uploaded without a fresh complete-file download and review.
