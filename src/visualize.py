"""Stage 4: Visualization.

TODO(Stage 4a - ASCII):
- Implement print_grid(simulation) that prints the grid to the terminal,
  one character per cell (e.g. '.' empty, 'p' plant, 'h' herbivore, 'X' predator).

TODO(Stage 4b - matplotlib, later):
- Replace/extend with a matplotlib animation (FuncAnimation) that updates
  each tick, and a second subplot plotting population_counts() over time
  from simulation.history.
"""
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
from matplotlib.colors import ListedColormap
from .simulation import Simulation
from .organism import Species

SPECIES_TO_INT = {
    Species.PLANT: 1,
    Species.HERBIVORE: 2,
    Species.PREDATOR: 3
}

CMAP = ListedColormap(['black', 'green', 'yellow', 'red'])

def print_grid(simulation) -> None:
    raise NotImplementedError

def run_animation(sim:Simulation, tick: int) -> None:
    fig, (ax_grid, ax_pop) = plt.subplots(1,2,figsize=(12,5))

    grid_array = _build_grid_array(sim)
    img = ax_grid.imshow(grid_array, cmap=CMAP, vmin=0, vmax=3)
    ax_grid.set_title("Ecosystem Grid")

    ax_pop.set_xlim(0, tick)
    ax_pop.set_ylim(0, 100)
    ax_pop.set_title("Population Over Time")
    line_plant,   = ax_pop.plot([], [], color = "green", label = "Plant")
    line_herb,   = ax_pop.plot([], [], color = "orange", label = "Herbivore")
    line_pred,   = ax_pop.plot([], [], color = "red", label = "Predator")
    ax_pop.legend()

    def update(frame):
        sim.step()
        sim.history.append(sim.population_counts())

        img.set_data(_build_grid_array(sim))

        ticks_so_far = (list(range(len(sim.history))))
        line_plant.set_data(ticks_so_far, [h[Species.PLANT] for h in sim.history])
        line_herb.set_data(ticks_so_far, [h[Species.HERBIVORE] for h in sim.history])
        line_pred.set_data(ticks_so_far, [h[Species.PREDATOR] for h in sim.history])

        return img, line_herb, line_plant, line_pred
    ani = animation.FuncAnimation(fig, update, frames=tick, interval = 200, blit=True)
    plt.tight_layout()
    plt.show()


def _build_grid_array(sim:Simulation) -> np.ndarray:
    arr = np.zeros((sim.grid.height, sim.grid.width), dtype=int)
    for pos, organism in sim.grid.cells.items():
        arr[pos.y, pos.x] = SPECIES_TO_INT[organism.species]
    return arr