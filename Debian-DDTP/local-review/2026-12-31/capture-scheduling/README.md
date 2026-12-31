# DDTP capture scheduling

Capture capacity now considers hash-bound, completed local semantic comparisons with current five-tool QA. It also avoids recapturing recently observed revisions that already have matching local comparisons. These records are advisory and do not count as independent account approvals.

The scheduler unit test passed. A live capture completed successfully with 20 records after the initial change; the following capture was started after duplicate filtering was added. Existing review packets remain available.
