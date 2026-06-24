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

from .grid import Grid


class Simulation:
    def __init__(self, width: int, height: int):
        self.grid = Grid(width, height)
        self.organisms: list = []
        self.history: list[dict] = []

    def step(self) -> None:
        raise NotImplementedError

    def population_counts(self) -> dict:
        raise NotImplementedError

    def run(self, ticks: int) -> None:
        for _ in range(ticks):
            self.step()
            self.history.append(self.population_counts())
