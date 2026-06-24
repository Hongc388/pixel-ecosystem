"""Entry point for Pixel Ecosystem.

TODO: once Stage 1-2 are implemented, wire this up to:
    sim = Simulation(width=20, height=10)
    # TODO: seed the grid with some initial organisms
    sim.run(ticks=50)
"""

from src.simulation import Simulation


def main() -> None:
    sim = Simulation(width=20, height=10)
    raise NotImplementedError("Seed the simulation and run it")


if __name__ == "__main__":
    main()
