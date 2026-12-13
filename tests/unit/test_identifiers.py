from uuid import UUID

from health_platform_core.utils.identifiers import new_run_id

def test_run_ids_are_valid_and_unique():
    first = new_run_id()
    second = new_run_id()
    assert UUID(first).version == 4
    assert first != second