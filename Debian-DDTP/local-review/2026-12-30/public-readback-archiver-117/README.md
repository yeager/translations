# Public readback archiver

The user timer archives up to 100 exact public translations per run. It requires the ordered-account audit, a matching public readback, and matching current source and candidate hashes. The shared publisher lock protects the archive checkout. The index prevents duplicate exports.

The script uses the existing DDTP workspace modules. Public readback does not establish signed archive inclusion or independent human review. The first runs archived 200 identities successfully.
