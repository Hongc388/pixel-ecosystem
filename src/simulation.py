"""Stage 2-3: Behavior and state tracking.

TODO(Stage 2 - Behavior):
- Implement a `Simulation` class that holds a Grid and a list[Organism].
- Implement step() that, each tick:
    - moves organisms
    - lets predators eat herbivores, herbivores eat plants
    - applies energy gain/loss, removes dead organisms (energy <= 0)
    - handles reproduction above some energy threshold

TODO(Stage 3 - State & collections):
- Track population history as a list[dict[Species, int]], one entry per tick.
- Add a method `population_counts() -> dict[Species, int]`.
"""

import random
from collections import Counter

from .grid import Grid, Position
from .organism import Organism, Species


class Simulation:
    def __init__(self, width: int, height: int):
        self.grid = Grid(width, height)
        self.organisms: list = []
        self.history: list[dict] = []

    PREY_OF = {
        Species.HERBIVORE: Species.PLANT,
        Species.PREDATOR: Species.HERBIVORE,
    }

    def step(self) -> None:
        for organism in list(self.organisms):
            if organism not in self.organisms:  # killed earlier this tick
                continue
            prey_species = self.PREY_OF.get(organism.species)
            if prey_species is None:
                self._step_plant(organism)
            else:
                self._step_animal(organism, prey_species)
            if organism in self.organisms:  # check if still alive
                self._maybe_reproduce(organism, threshold=5.0, cost=2.0)

    def population_counts(self) -> dict:
        return Counter(organism.species for organism in self.organisms)

    def _step_plant(self, plant) -> None:
        if plant.energy <= 0:
            self._dead(plant)
            return
        plant.energy += 0.1  # Plants gain energy each tick

    def _step_animal(self, animal, prey_species) -> None:
        # check if dead
        if animal.energy <= 0:
            self._dead(animal)
            return
        # check for prey in neighboring cells
        prey_positions = [
            pos
            for pos in self.grid.neighbors(animal.position)
            if self.grid.get(pos) and self.grid.get(pos).species == prey_species
        ]
        if prey_positions:
            # eat a random prey
            prey_pos = random.choice(prey_positions)
            prey = self.grid.get(prey_pos)
            if prey_species == Species.PLANT:
                bite = min(prey.energy, 1.0)  # eat up to 1 energy
                animal.energy += bite
                prey.energy -= bite
            else:
                animal.energy += prey.energy
                self._dead(prey)
                self._move(animal, prey_pos)  # move to the prey's position
        else:
            # move to a random neighboring empty cell
            empty_positions = [
                pos
                for pos in self.grid.neighbors(animal.position)
                if self.grid.is_empty(pos)
            ]
            if empty_positions:
                new_pos = random.choice(empty_positions)
                self._move(animal, new_pos)

    def _dead(self, organism) -> None:
        if self.grid.get(organism.position) is organism:
            self.grid.set(organism.position, None)
        self.organisms.remove(organism)

    def _move(self, organism, new_pos: Position) -> None:
        self.grid.set(organism.position, None)
        organism.position = new_pos
        self.grid.set(new_pos, organism)
        organism.energy -= 0.2  # moving costs energy

    def _maybe_reproduce(self, organism, threshold: float, cost: float) -> None:
        if organism.energy < threshold:
            return
        empty_neighbors = [
            pos
            for pos in self.grid.neighbors(organism.position)
            if self.grid.is_empty(pos)
        ]
        if not empty_neighbors:
            return
        offspring_pos = random.choice(empty_neighbors)
        offspring = Organism(
            species=organism.species, energy=cost, position=offspring_pos
        )
        organism.energy -= cost
        self.grid.set(offspring_pos, offspring)
        self.organisms.append(offspring)

    def run(self, ticks: int) -> None:
        for _ in range(ticks):
            self.step()
            self.history.append(self.population_counts())
