import math
import zlib


def signal_to_radius(signal: int, max_radius: int) -> float:
    """Return how far from the centre a blip should be.

    A signal of 100 is at the centre (0). A signal of 0 is at the edge (max_radius).
    """
    return ((100-signal) / 100) * max_radius


def angle_for(bssid: str) -> int:
    """Give each access point its own fixed angle, from 0 to 359."""
    return zlib.crc32(bssid.encode()) % 360


def to_screen(centre: tuple[int, int], angle: float, radius: float) -> tuple[int, int]:
    """Turn an angle and a distance into x and y positions on the screen."""
    x = centre[0] + radius * math.cos(math.radians(angle))
    y = centre[1] + radius * math.sin(math.radians(angle))
    return round(x), round(y)
