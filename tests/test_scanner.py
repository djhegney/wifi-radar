from pathlib import Path

from wifi_radar.models import Network
from wifi_radar.scanner import parse_networks

SAMPLE = Path(__file__).parent.parent / "samples" / "netsh.txt"


def test_parses_networks():
    assert parse_networks(SAMPLE.read_text()) == [
        Network("HomeNet", "02:00:00:00:00:01", 92, "WPA2-Personal"),
        Network("Coffee Shop Guest", "02:00:00:00:00:02", 48, "Open"),
        Network("Upstairs", "02:00:00:00:00:03", 71, "WPA3-Personal"),
    ]