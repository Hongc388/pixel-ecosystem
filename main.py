"""Entry point for Pixel Ecosystem.

TODO: once Stage 1-2 are implemented, wire this up to:
    sim = Simulation(width=20, height=10)
    # TODO: seed the grid with some initial organisms
    sim.run(ticks=50)
"""

from src.simulation import Simulation
from src.grid import Position
from src.organism import Organism, Species
from src.visualize import run_animation
import random


def main() -> None:
    random.seed(42) # to make the simulation deterministic for testing

    sim = Simulation(width=20, height=10)

    # Seed the grid with some initial organisms
    for _ in range(10):
        pos = Position(random.randint(0, 19), random.randint(0, 9))
        if sim.grid.is_empty(pos):
            sim.grid.set(pos, Organism(species=Species.PLANT, energy=5.0, position=pos))
            sim.organisms.append(sim.grid.get(pos))
    for _ in range(5):
        pos = Position(random.randint(0, 19), random.randint(0, 9))
        if sim.grid.is_empty(pos):
            sim.grid.set(pos, Organism(species=Species.HERBIVORE, energy=10.0, position=pos))
            sim.organisms.append(sim.grid.get(pos))
    for _ in range(2):
        pos = Position(random.randint(0, 19), random.randint(0, 9))
        if sim.grid.is_empty(pos):
            sim.grid.set(pos, Organism(species=Species.PREDATOR, energy=15.0, position=pos))
            sim.organisms.append(sim.grid.get(pos))
    
    run_animation(sim, tick=100)
    print("Final population counts:", sim.population_counts())

if __name__ == "__main__":
    main()
