# Review retry and ordering fixes

The locked Malin recheck now follows the same retry rules as initial selection. Targeted review jobs require comparison evidence at or after the preceding account receipt. An uncertain POST is still never replayed. Eight focused tests passed.
