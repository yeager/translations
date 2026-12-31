# Lookup backoff

Increased retry delay for incomplete historical description lookups from 60 to 900 seconds to give other packages room in the promotion queue. Existing lookup cursor is retained. Eleven offline lookup and recovery tests passed.
