from wifi_radar.models import Network


def parse_networks(text: str) -> list[Network]:
    """Turn the output of netsh into a list of networks."""
    networks = []

    for line in text.splitlines():
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()

        if key.startswith("SSID"):
            ssid = value

        if key == "Authentication":
            security = value

        if key.startswith("BSSID"):
            bssid = value

        if key == "Signal":
            signal = int(value.strip("%"))
            networks.append(Network(ssid, bssid, signal, security))

    return networks