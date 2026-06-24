# Pixel Ecosystem

A grid-based predator/prey life simulation, built stage by stage to explore
Python's data types along the way.

## Setup

```sh
cd pixel-ecosystem
source venv/bin/activate
pip install -r requirements.txt
```

## Stages

1. **Core types** (`src/organism.py`, `src/grid.py`)
   `Species` Enum, `Organism` dataclass, `Position` NamedTuple, `Grid`.
2. **Behavior** (`src/simulation.py`)
   Movement, eating, energy, reproduction.
3. **State & collections** (`src/simulation.py`)
   Population history tracking with dicts/lists.
4. **Visualization** (`src/visualize.py`)
   ASCII grid printing, then matplotlib animation + population charts.

## Open-ended extras (any time after stage 4)

- Genetics/mutation on reproduction (mutable vs. immutable type tradeoffs)
- Weather/seasons affecting energy drain
- Save/load simulation state to JSON (serialization)
- Config system for tunable rules (Enum + dataclass)
- Larger grids / performance (multiprocessing, numpy arrays)

## Files

```
pixel-ecosystem/
  main.py              entry point
  src/
    organism.py         Species, Organism
    grid.py              Position, Grid
    simulation.py        Simulation (behavior + state)
    visualize.py          ASCII / matplotlib rendering
```

Each module has TODO comments marking what to implement at each stage —
fill them in, run `main.py`, and ask for help on specifics as you go.
