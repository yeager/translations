# Local model waiter fairness

Foreground reviewers retain a shared waiting signal so successive background requests cannot jump ahead. Background admission still has a bounded wait to prevent indefinite starvation. One inference slot remains in use. Nine tests passed. Running processes adopt the change on their next invocation.
