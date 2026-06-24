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

from .grid import Grid, Position
from .organism import Species
import random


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
        for organism in self.organisms:
            prey_species = self.PREY_OF.get(organism.species)
            if prey_species is None:
                self._step_plant(organism)
            else:
                self._step_animal(organism, prey_species)

    def population_counts(self) -> dict:
        raise NotImplementedError

    def run(self, ticks: int) -> None:
        for _ in range(ticks):
            self.step()
            self.history.append(self.population_counts())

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
            pos for pos in self.grid.neighbors(animal.position) 
            if self.grid.get(pos) and self.grid.get(pos).species == prey_species]
        if prey_positions:
            # eat a random prey
            prey_pos = random.choice(prey_positions)
            prey = self.grid.get(prey_pos)
            animal.energy += prey.energy  # gain energy from eating
            self._dead(prey)  # remove the prey from the simulation
            self._move(animal, prey_pos)  # move to the prey's position
        else:
            # move to a random neighboring empty cell
            empty_positions = [
                pos for pos in self.grid.neighbors(animal.position) 
                if self.grid.is_empty(pos)]
            if empty_positions:
                new_pos = random.choice(empty_positions)
                self._move(animal, new_pos)

    def _dead(self, organism) -> None:
        self.grid.set(organism.position, None)
        self.organisms.remove(organism)
    
    def _move(self, organism, new_pos: Position) -> None:
        self.grid.set(organism.position, None)
        organism.position = new_pos
        self.grid.set(new_pos, organism)