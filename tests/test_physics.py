import pytest
import math

from stellar_emulator.physics import log_luminosity

def test_sun_has_zero_log_luminosity():
    assert log_luminosity(radius=1.0, teff=5772.0) == pytest.approx(0.0)

def test_ten_times_the_radius_gives_100_times_the_luminosity():
    assert log_luminosity(radius=10.0, teff=5772.0) == pytest.approx(2.0)

def test_twice_the_temperature_gives_16_times_the_luminosity():
    assert log_luminosity(radius=1.0, teff=2*5772.0) == pytest.approx(4*math.log10(2))
