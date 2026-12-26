import random

from wifi_radar.models import Network

NETWORKS = [
    Network("HomeNet", "02:00:00:00:00:01", 92, "WPA2-Personal"),
    Network("Coffee Shop Guest", "02:00:00:00:00:02", 48, "Open"),
    Network("Upstairs", "02:00:00:00:00:03", 71, "WPA3-Personal"),
    Network("Definitely Not A Van", "02:00:00:00:00:04", 35, "WPA2-Personal"),
    Network("Pretty Fly For A Wi-Fi", "02:00:00:00:00:05", 60, "WPA2-Personal"),
    Network("Free Airport WiFi", "02:00:00:00:00:06", 18, "Open"),
]


def fake_scan() -> list[Network]:
    """Return the made-up networks, with signals that wobble like real ones."""
    return [
        Network(n.ssid, n.bssid, n.signal + random.randint(-4, 4), n.security)
        for n in NETWORKS
    ]
