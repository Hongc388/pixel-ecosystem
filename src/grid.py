"""Stage 1: Core types — Position and Grid.

TODO(Stage 1):
- Define `Position` as a NamedTuple with x: int, y: int.
  (Why NamedTuple/tuple instead of a list? Think immutability + hashability,
  e.g. needing positions as dict keys or set members.)
- Define a `Grid` class wrapping a 2D structure (list of lists, or a
  dict[Position, Organism] — try both later and compare).
- Add methods: get(pos), set(pos, organism), neighbors(pos), is_empty(pos).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, NamedTuple

if TYPE_CHECKING:
    from .organism import Organism


class Position(NamedTuple):
    x: int
    y: int


class Grid:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        # TODO: choose your underlying storage and initialize it
        self.cells: dict[Position, "Organism"] = {}
        # self.cell: List[List[Organism|None]] = [[None for _ in range(width)] for _ in range(height)]

    def get(self, pos: Position) -> "Organism | None":
        return self.cells.get(pos)

    def set(self, pos: Position, organism: "Organism | None") -> None:
        if organism is None:
            self.cells.pop(pos, None)
        else:
            self.cells[pos] = organism

    def neighbors(self, pos: Position) -> list[Position]:
        candidates = [
            Position(pos.x + 1, pos.y),
            Position(pos.x - 1, pos.y),
            Position(pos.x, pos.y + 1),
            Position(pos.x, pos.y - 1),
        ]

        return [
            p for p in candidates if 0 <= p.x < self.width and 0 <= p.y < self.height
        ]

    def is_empty(self, pos: Position) -> bool:
        return self.get(pos) is None
