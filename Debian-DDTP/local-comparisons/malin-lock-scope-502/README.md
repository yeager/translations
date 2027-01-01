# Malin review lock scope

Precompute grouped local comparisons before acquiring the package lock. Revalidate the live source, ownership and review state under the lock before posting. Ten existing tests passed. Restarted the worker while holding the global write gate.
