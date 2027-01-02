# Model queue SQLite contention

Concurrent access could exceed the previous SQLite busy wait. The model HTTP queue now uses bounded busy retries and randomized polling. The focused tests include a database held for over one second. Four tests passed. Existing live processes load the updated code at their next normal invocation.

Run `python3 -m unittest test_ddtp_model_queue`.
