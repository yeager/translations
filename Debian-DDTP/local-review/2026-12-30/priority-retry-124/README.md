# Priority retry 124

Revised candidates were source-compared. Retries require an exact old conflict, matching source and description ID, an elapsed cooldown and an explicit new candidate hash. The existing submission preflight and paced write gate still apply. Four unit tests passed. A retry authorization is not proof of submission or publication.
