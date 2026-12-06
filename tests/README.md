# Tests and evidence

Phase 01 tests cover the real diagnostic boundary, safe defaults and package shape.
They do not test database privacy. Other suite directories reserve future work with
their phase and expected assertions documented.

Run python -m pytest from the repository root after installing the dev extra.
No test uses customer data, live credentials or external databases.

Future integration, differential, security and property tests must run on declared real
database versions and independent synthetic expected outputs. A missing Docker engine
or missing external service means not run, never passed. Keep expected failures distinct
from unsupported security cases, which must reject safely.
