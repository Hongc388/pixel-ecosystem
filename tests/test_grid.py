from src.grid import Grid, Position
from src.organism import Organism, Species


def test_empty_cell_returns_none():
    grid = Grid(5, 5)
    assert grid.get(Position(2, 2)) is None


def test_set_and_get_organism():
    grid = Grid(5, 5)
    pos = Position(1, 1)
    org = Organism(species=Species.PLANT, energy=5.0, position=pos)
    grid.set(pos, org)
    assert grid.get(pos) is org


def test_is_empty():
    grid = Grid(5, 5)
    pos = Position(0, 0)
    assert grid.is_empty(pos) is True
    org = Organism(species=Species.PLANT, energy=5.0, position=pos)
    grid.set(pos, org)
    assert grid.is_empty(pos) is False


def test_set_none_clears_cell():
    grid = Grid(5, 5)
    pos = Position(3, 3)
    org = Organism(species=Species.PLANT, energy=5.0, position=pos)
    grid.set(pos, org)
    grid.set(pos, None)
    assert grid.is_empty(pos) is True


def test_neighbors_center():
    grid = Grid(5, 5)
    neighbors = grid.neighbors(Position(2, 2))
    assert len(neighbors) == 4


def test_neighbors_corner():
    grid = Grid(5, 5)
    neighbors = grid.neighbors(Position(0, 0))
    assert len(neighbors) == 2


def test_neighbors_edge():
    grid = Grid(5, 5)
    neighbors = grid.neighbors(Position(0, 2))
    assert len(neighbors) == 3
