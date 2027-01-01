"""Tests for Track 5 Day 14 observations."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.observe import (
    germany_series, germany_peak, germany_alert,
    france_kp_series, france_latest_kp, france_alert,
    italy_series, italy_peak_sst, italy_alert,
)


def test_germany_series_length():
    assert len(germany_series()) == 24


def test_germany_peak_wind():
    p = germany_peak()
    assert p["wind_kmh"] == 20.7
    assert p["time"] == "2027-01-01T22:00"


def test_germany_alert_not_fired():
    assert germany_alert() is False
    assert germany_alert(50.0) is False


def test_germany_alert_fires_at_low_threshold():
    assert germany_alert(10.0) is True


def test_france_kp_series_nonempty():
    assert len(france_kp_series()) > 0


def test_france_latest_kp():
    latest = france_latest_kp()
    assert latest["kp"] == 2.67
    assert latest["time"] == "2027-01-01T00:00:00"


def test_france_alert_not_fired():
    assert france_alert() is False
    assert france_alert(5.0) is False


def test_france_alert_fires_at_low_threshold():
    assert france_alert(1.0) is True


def test_italy_series_length():
    assert len(italy_series()) == 24


def test_italy_peak_sst():
    p = italy_peak_sst()
    assert p["sst_c"] == 15.0


def test_italy_alert_not_fired():
    assert italy_alert() is False
    assert italy_alert(28.0) is False


def test_italy_alert_fires_at_low_threshold():
    assert italy_alert(10.0) is True


def test_all_series_have_time():
    for r in germany_series() + italy_series():
        assert "time" in r
    for r in france_kp_series():
        assert "time" in r
