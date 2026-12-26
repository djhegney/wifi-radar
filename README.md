# Wi-Fi radar

![Radar showing made-up networks](radar.png)

Shows nearby Wi-Fi networks as blips on an animated radar screen. Stronger signals sit closer to the centre.

Status: early development. It runs on made-up networks for now.

## Setup

To show the real networks around you (Windows only):

```powershell
python -m wifi_radar.app --live
```

Needs Python 3.10 or later.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
python -m wifi_radar.app
```

Press Esc to quit.

## How to read it

- Distance from the centre: signal strength
- Green blip: secured network
- Orange blip: open network
- Angle: not a real direction. A normal Wi-Fi card can't tell where a signal comes from, so each network gets a fixed angle based on its address.

## Roadmap

- [x] Animated radar with fake networks
- [x] Place blips by signal strength
- [x] Read real networks on Windows

The sample scan in this repo is invented.
