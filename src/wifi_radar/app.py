import sys

import pygame


from wifi_radar.scanner import scan
from wifi_radar.fake import fake_scan
from wifi_radar.geometry import angle_for, signal_to_radius, to_screen
from wifi_radar.models import Network

SIZE = 800
CENTRE = (SIZE // 2, SIZE // 2)
MAX_RADIUS = 340
SWEEP_SPEED = 90  # degrees per second
SCAN_EVERY = 4  # seconds

BACKGROUND = (4, 14, 8)
GRID = (20, 80, 40)
GREEN = (80, 255, 130)
ORANGE = (255, 160, 50)


def fade(colour: tuple[int, int, int], brightness: float) -> tuple[int, int, int]:
    """Mix a colour towards the background. Brightness runs from 0 to 1."""
    return tuple(round(b + (c - b) * brightness) for c, b in zip(colour, BACKGROUND))


def draw_grid(screen: pygame.Surface) -> None:
    for ring in range(1, 5):
        pygame.draw.circle(screen, GRID, CENTRE, MAX_RADIUS * ring // 4, 1)
    for angle in range(0, 180, 45):
        start = to_screen(CENTRE, angle, MAX_RADIUS)
        end = to_screen(CENTRE, angle + 180, MAX_RADIUS)
        pygame.draw.line(screen, GRID, start, end)


def draw_sweep(screen: pygame.Surface, sweep: float) -> None:
    """Draw the moving beam, with a trail that fades out behind it."""
    for step in range(50, 0, -1):
        points = [
            CENTRE,
            to_screen(CENTRE, sweep - step, MAX_RADIUS),
            to_screen(CENTRE, sweep - step + 1.5, MAX_RADIUS),
        ]
        pygame.draw.polygon(screen, fade(GREEN, 0.35 * (1 - step / 50)), points)
    pygame.draw.line(screen, GREEN, CENTRE, to_screen(CENTRE, sweep, MAX_RADIUS), 2)


def draw_blip(
    screen: pygame.Surface, font: pygame.font.Font, network: Network, sweep: float
) -> None:
    """Draw one network. It flashes as the beam passes, then fades."""
    angle = angle_for(network.bssid)
    radius = signal_to_radius(network.signal, MAX_RADIUS)
    position = to_screen(CENTRE, angle, radius)

    degrees_since_beam = (sweep - angle) % 360
    brightness = max(0.3, 1 - degrees_since_beam / 300)
    colour = fade(ORANGE if network.security == "Open" else GREEN, brightness)

    pygame.draw.circle(screen, colour, position, 4 + round(5 * brightness))
    label = font.render(f"{network.ssid} {network.signal}%", True, colour)
    label_x = position[0] + 13
    if label_x + label.get_width() > SIZE:  # no room on the right, so go left
        label_x = position[0] - 13 - label.get_width()
    screen.blit(label, (label_x, position[1] - 9))


def draw(
    screen: pygame.Surface, font: pygame.font.Font, networks: list[Network], sweep: float
) -> None:
    screen.fill(BACKGROUND)
    draw_sweep(screen, sweep)
    draw_grid(screen)
    for network in networks:
        draw_blip(screen, font, network, sweep)


def main() -> None:
    pygame.init()
    pygame.display.set_caption("Wi-Fi radar")
    screen = pygame.display.set_mode((SIZE, SIZE))
    font = pygame.font.Font(None, 22)
    clock = pygame.time.Clock()

    get_networks = scan if "--live" in sys.argv else fake_scan
    networks = get_networks()
    since_scan = 0.0
    sweep = 0.0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        seconds = clock.tick(60) / 1000
        sweep = (sweep + SWEEP_SPEED * seconds) % 360
        since_scan += seconds
        if since_scan >= SCAN_EVERY:
            networks = get_networks()
            since_scan = 0.0

        draw(screen, font, networks, sweep)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
