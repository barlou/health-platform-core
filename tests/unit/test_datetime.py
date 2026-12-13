from datetime import datetime, timedelta, timezone

import pytest

from heatlh_platform_core.utils.datetime import to_utc, utc_now

def test_utc_now_is_timezone_aware_utc():
    assert utc_now().tzinfo == timezone.utc
    
def test_to_utc_converts_offset():
    value = datetime(2026, 1, 1, 12, tzinfo=timezone(timedelta(hours=2)))
    assert to_utc(value).hour == 10

def test_to_utc_rejects_naive_datetime():
    with pytest.raises(ValueError):
        to_utc(datetime(2026, 1, 1))