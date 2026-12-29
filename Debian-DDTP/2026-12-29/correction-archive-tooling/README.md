# DDTP correction archive

The publisher snapshots correction files, owner save receipts, separate comparison results and public checks into content-addressed folders. Public checks with pending or different text do not establish publication. Automated language and terminology checks cannot guarantee semantic accuracy.

The systemd user timer runs every 15 minutes. It shares the reviewed-batch publisher lock and scans snapshots for secrets before committing. The service uses the local reviewed-batch publisher module. Paths in the unit files refer to the original workspace and must be adjusted when installing elsewhere.
