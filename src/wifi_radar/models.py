from dataclasses import dataclass


@dataclass
class Network:
    ssid: str  # the network's name
    bssid: str  # the access point's unique address
    signal: int  # 0 (weakest) to 100 (strongest)
    security: str  # for example "WPA2-Personal" or "Open"
