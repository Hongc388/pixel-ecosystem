"""Stage 1: Core types — Organism and Species.

TODO(Stage 1):
- Define a `Species` Enum with members like PLANT, HERBIVORE, PREDATOR.
- Define an `Organism` dataclass with fields:
    species: Species
    energy: float
    position: "Position"  # see grid.py for Position type
- Think about why Enum is a better fit here than plain strings,
  and why dataclass is a better fit than a plain dict.
"""

from dataclasses import dataclass
from enum import Enum


class Species(Enum):
    pass  # TODO: add members


@dataclass
class Organism:
    pass  # TODO: add fields
