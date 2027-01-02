# Dedicated local review inference

Malin uses a separate loopback model endpoint and lock. The service is stopped when unneeded and capped at 6 GiB. Read-only advisory workers use background priority on subsequent runs. Compact response decoding remains opt-in pending measured quality and speed. Live review and write gates remain unchanged.
