from wifi_radar.geometry import signal_to_radius


def test_full_signal_is_at_the_centre():
    assert signal_to_radius(100, max_radius=200) == 0


def test_no_signal_is_at_the_edge():
    assert signal_to_radius(0, max_radius=200) == 200


def test_strong_signal_is_close_in():
    assert signal_to_radius(75, max_radius=200) == 50
