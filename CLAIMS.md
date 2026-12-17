# Claims

Every capability the README and llms.txt state, mapped to the code that does it, where it is called, and the test that
fails when it stops being true (ci-shared gate, CLM-1..CLM-7).

| id | claim | source | status | code | wired | test | note |
|---|---|---|---|---|---|---|---|
| C1 | verifies every file against Zenodo's md5 | README.md, llms.txt | shipped | tools/sync_zenodo.py::fetch_verified | tools/sync_zenodo.py: fetch_verified(http, d, tmp) | tests/test_sync_zenodo.py::TestMirror::test_md5_mismatch_refuses_and_writes_nothing | |
| C2 | it cannot see drafts | README.md | shipped | tools/sync_zenodo.py::validate_record | tools/sync_zenodo.py: validate_record(r) | tests/test_sync_zenodo.py::TestMirror::test_unpublished_record_refuses | anonymous API: drafts are never listed; a non-published record refuses |
| C3 | only reads (anonymous GET) | llms.txt | shipped | tools/sync_zenodo.py::Http::_check | tools/sync_zenodo.py: self._check(url, method) | tests/test_sync_zenodo.py::TestMirror::test_only_get_requests_to_zenodo | |
