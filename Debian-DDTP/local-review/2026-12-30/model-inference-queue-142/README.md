# Local inference queue

The local model server has one slot. New callers now serialize inference requests using a process lock before starting the HTTP timeout. This avoids timing out requests while they wait in the server queue. The lock wait is bounded. Three tests passed. Already-running processes retain their loaded code until their next invocation.
