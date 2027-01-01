# Single ranked submission windows

The parent selects the global Popcon priority. Its child processes one package before the parent ranks again, avoiding a duplicate full queue scan. Live validation and paced writes remain in place. Six priority/retry tests passed. Restarted under the submission lock.
