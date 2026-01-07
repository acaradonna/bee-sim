from __future__ import annotations

import sys
from pathlib import Path

# Ensure local package imports work without installation
ROOT = Path(__file__).resolve().parents[1]
src_path = ROOT / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

import pygame  # type: ignore

from bee_sim.colony import Colony
from bee_sim.core.simulation import Simulation, SimulationConfig


WIDTH, HEIGHT = 800, 800
SCALE = 0.2  # pixels per meter for demo
BEE_COLOR = (255, 215, 0)
BG_COLOR = (10, 10, 30)


def world_to_screen(x: float, y: float) -> tuple[int, int]:
    # Center hive at screen center and flip y for screen coordinates
    sx = int(WIDTH / 2 + x * SCALE)
    sy = int(HEIGHT / 2 - y * SCALE)
    return sx, sy


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bee-Sim Demo")
    clock = pygame.time.Clock()

    colony = Colony()
    colony.populate(200)

    def step(dt: float, i: int):
        colony.step(dt)

    def on_frame(i: int, t: float):
        screen.fill(BG_COLOR)
        for (x, y) in colony.positions():
            sx, sy = world_to_screen(x, y)
            pygame.draw.circle(screen, BEE_COLOR, (sx, sy), 2)
        pygame.display.flip()

    sim = Simulation(SimulationConfig(dt=0.05, duration=1e9), step, on_frame=on_frame)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        # Cap to ~60 FPS, advance several sim steps per frame for smoother motion
        for _ in range(3):
            sim.step_once()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
