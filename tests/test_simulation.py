from src.grid import Position
from src.organism import Organism, Species
from src.simulation import Simulation


def make_sim():
    return Simulation(width=10, height=10)


def place(sim, species, energy, x, y):
    pos = Position(x, y)
    org = Organism(species=species, energy=energy, position=pos)
    sim.grid.set(pos, org)
    sim.organisms.append(org)
    return org


# --- _dead ---


def test_dead_removes_from_organisms():
    sim = make_sim()
    org = place(sim, Species.PLANT, 5.0, 1, 1)
    sim._dead(org)
    assert org not in sim.organisms


def test_dead_clears_grid_cell():
    sim = make_sim()
    org = place(sim, Species.PLANT, 5.0, 1, 1)
    sim._dead(org)
    assert sim.grid.is_empty(Position(1, 1))


# --- _move ---


def test_move_updates_position():
    sim = make_sim()
    org = place(sim, Species.HERBIVORE, 10.0, 2, 2)
    new_pos = Position(3, 2)
    sim._move(org, new_pos)
    assert org.position == new_pos


def test_move_clears_old_cell():
    sim = make_sim()
    org = place(sim, Species.HERBIVORE, 10.0, 2, 2)
    sim._move(org, Position(3, 2))
    assert sim.grid.is_empty(Position(2, 2))


def test_move_costs_energy():
    sim = make_sim()
    org = place(sim, Species.HERBIVORE, 10.0, 2, 2)
    sim._move(org, Position(3, 2))
    assert org.energy < 10.0


def test_move_occupies_new_cell():
    sim = make_sim()
    org = place(sim, Species.HERBIVORE, 10.0, 2, 2)
    new_pos = Position(3, 2)
    sim._move(org, new_pos)
    assert sim.grid.get(new_pos) is org


# --- plant behavior ---


def test_plant_gains_energy():
    sim = make_sim()
    plant = place(sim, Species.PLANT, 5.0, 0, 0)
    sim._step_plant(plant)
    assert plant.energy > 5.0


def test_plant_dies_when_energy_zero():
    sim = make_sim()
    plant = place(sim, Species.PLANT, 0.0, 0, 0)
    sim._step_plant(plant)
    assert plant not in sim.organisms


# --- zombie guard ---


def test_dead_organism_skipped_in_step():
    sim = make_sim()
    plant = place(sim, Species.PLANT, 5.0, 0, 0)
    _herb = place(sim, Species.HERBIVORE, 10.0, 0, 1)
    sim._dead(plant)
    # step should not crash even though plant is in snapshot but already dead
    sim.step()


# --- predator eats herbivore: predator must not be wiped when herbivore dies next tick ---


def test_predator_survives_after_eating_herbivore():
    sim = make_sim()
    # predator inserted first so it processes before herbivore this tick
    pred = place(sim, Species.PREDATOR, 5.0, 2, 1)
    herb = place(sim, Species.HERBIVORE, 5.0, 2, 2)  # adjacent to predator

    # force predator to eat herbivore directly
    sim._step_animal(pred, Species.HERBIVORE)

    # herb should be immediately dead and removed
    assert herb not in sim.organisms
    assert pred.position == Position(2, 2)  # pred moved to herb's old cell
    assert pred in sim.organisms
    assert sim.grid.get(Position(2, 2)) is pred


# --- population counts ---


def test_population_counts():
    sim = make_sim()
    place(sim, Species.PLANT, 5.0, 0, 0)
    place(sim, Species.PLANT, 5.0, 1, 0)
    place(sim, Species.HERBIVORE, 10.0, 2, 0)
    counts = sim.population_counts()
    assert counts[Species.PLANT] == 2
    assert counts[Species.HERBIVORE] == 1
    assert counts[Species.PREDATOR] == 0
