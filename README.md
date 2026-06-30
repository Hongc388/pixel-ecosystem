# Pixel Ecosystem

> A grid-based life simulation — from genetic mutation to planetary climate — built stage by stage in Python.

---

## Quick Start

```sh
cd pixel-ecosystem
source venv/bin/activate
pip install -r requirements.txt
python main.py
pytest
```

---

## Documentation

| Document | What it covers |
|----------|---------------|
| [doc/SPEC.html](doc/SPEC.html) | Full project specification — three pillars (Species, Environment, Time), scale (macro→micro), evolution system, architecture goals, language strategy |
| [doc/PLAN.html](doc/PLAN.html) | Timeline (7 phases), development method, testing strategy, branching rules, refactor guide, risks |
| [doc/EXPERIMENT.html](doc/EXPERIMENT.html) | Experiment design, observation angles, variable separation, genetic-level view, monitor system, dashboard panels, data export |

---

## Project Structure

```
pixel-ecosystem/
  main.py              entry point
  src/
    organism.py        Species, Organism
    grid.py            Position, Grid
    simulation.py      Simulation (behavior + state)
    visualize.py       matplotlib animation
  tests/
    test_grid.py
    test_simulation.py
  doc/
    SPEC.html          project specification
    PLAN.html          timeline & development method
    EXPERIMENT.html    experiment & monitor framework
```

---

## Stages Completed

| # | Stage | What was built |
|---|-------|----------------|
| 1 | Core types | `Species` Enum, `Organism` dataclass, `Position` NamedTuple, `Grid` |
| 2 | Behavior | Movement, eating, energy, reproduction, zombie guard |
| 3 | State & collections | Population history, `Counter`-based counts |
| 4 | Visualization | Live grid animation + population chart (matplotlib) |

---

## What's Next

**Phase 1 — Realism** (see [PLAN.html](PLAN.html) for full timeline)

1. Agent-based refactor — `Plant`, `Herbivore`, `Predator` subclasses each with `act(sim)`
2. Per-individual `Traits` — speed, perception, size, aggression, max_age
3. Sensory system — organisms perceive only within perception range
4. Decision-making movement — flee, chase, graze, wander
5. Sexual reproduction, aging, energy decay

**Long-term** — genetics & evolution, food web, weather system, biomes, procedural maps.
Full roadmap in [SPEC.html](SPEC.html) · Experiment design in [EXPERIMENT.html](EXPERIMENT.html).
