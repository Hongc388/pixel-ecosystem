# Pixel Ecosystem

> A grid-based predator/prey life simulation built stage by stage, exploring Python data types along the way.

---

## Quick Start

```sh
cd pixel-ecosystem
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

---

## Project Structure

```
pixel-ecosystem/
  main.py              entry point
  src/
    organism.py        Species, Organism
    grid.py            Position, Grid
    simulation.py      Simulation (behavior + state)
    visualize.py       matplotlib rendering
  tests/
    test_grid.py
    test_simulation.py
```

---

## Stages

| # | Stage | Files | What you build |
|---|-------|-------|----------------|
| 1 | Core types | `organism.py`, `grid.py` | `Species` Enum, `Organism` dataclass, `Position` NamedTuple, `Grid` |
| 2 | Behavior | `simulation.py` | Movement, eating, energy, reproduction |
| 3 | State & collections | `simulation.py` | Population history with dicts/lists |
| 4 | Visualization | `visualize.py` | Live grid animation + population chart |

---

## Roadmap

### Next up — Organism behaviour

| Feature | Description |
|---------|-------------|
| **Sexual reproduction** | Animals need a same-species neighbour to mate; variable litter size (1 most likely); chance of death during labour for larger litters |
| **Wind/animal pollination** | Plants spread seeds to distant cells via wind, or hitch a ride on passing animals |
| **Aging** | Organisms die after a species-specific max age regardless of energy |
| **Energy decay** | Organisms lose energy each tick just by existing (metabolic cost) |

### Next up — Environment

| Feature | Description |
|---------|-------------|
| **Seasons** | Plant growth cycles through spring (fast) to winter (slow), rippling up the food chain |
| **Terrain** | Cells have water level, soil richness, elevation; wetter cells boost plants, water blocks movement |

---

### Architecture goals

#### Realism system
All realistic behaviours build on each other in this order — each layer depends on the one above it:

| Layer | Feature | Description |
|-------|---------|-------------|
| 1 | **Per-individual traits** | Each organism has `speed`, `perception`, `size`, `aggression` — the data that drives all decisions below |
| 2 | **Sensory system** | Organisms only perceive cells within their `perception` range; blind to threats outside it |
| 3 | **Decision-making movement** | Herbivore sees predator → flee; sees plant → approach; predator sees prey → chase; nothing in range → wander |
| 4 | **Combat probability** | Predator catching prey isn't guaranteed — larger/more aggressive predator wins more often; small prey occasionally escapes |
| 5 | **Gestation & parental care** | Mating triggers a gestation period (N ticks); offspring born after; parent stays nearby for M ticks with reduced movement, making them vulnerable |

#### Agent-based design
Each species becomes its own subclass with an `act(grid)` method:

```
Organism (base)
├── Plant.act()       — grow, spread seeds
├── Herbivore.act()   — graze, flee, mate
└── Predator.act()    — hunt, patrol, rest
```

New species can be added without touching existing code. Each subclass carries its own unique attributes and strategies.

#### Per-individual traits
Every organism gets a `Traits` dataclass so individuals within the same species differ from each other:

```python
@dataclass
class Traits:
    speed: float             # cells moved per tick
    perception: float        # sensing range for prey/mates
    aggression: float        # likelihood to attack vs flee
    energy_efficiency: float # energy extracted from food
    max_age: int             # lifespan in ticks

@dataclass
class Organism:
    species: Species
    energy: float
    position: Position
    age: int = 0
    traits: Traits = None
```

On reproduction, offspring inherit parent traits with a small random mutation — the foundation for natural selection. Build this alongside the agent-based refactor.

---

### Long-term — Ecology & Evolution

| Feature | Description |
|---------|-------------|
| **Food web** | Omnivores, scavengers, decomposers, parasites — a proper web not just a linear chain |
| **Social behaviour** | Herding, pack hunting, territorial marking |
| **Genetics & natural selection** | Traits passed down with mutation; better-adapted individuals survive longer |
| **Disease & immunity** | Pathogens spread between neighbours; immunity develops over generations |

### Long-term — World & Environment

| Feature | Description |
|---------|-------------|
| **Water flow** | Water spreads from high to low elevation, forming rivers and lakes dynamically |
| **Weather system** | Driven by a full cause-and-effect chain (see below) |
| **Climate zones & biomes** | Different grid regions produce coexisting ecosystems (rainforest, desert, tundra, savanna) |
| **Procedural map generation** | Terrain, water, and elevation generated automatically each run |

#### Weather cause-and-effect chain

Weather is not random — each change happens for a reason and cascades into the ecosystem:

```
Season
  └─► Sun intensity → Temperature
        └─► Temperature + soil moisture → Evaporation → Humidity
              └─► Humidity + elevation → Precipitation (rain / snow / drought)
                    └─► Soil moisture
                          └─► Plant growth rate
                                └─► Herbivore food supply
                                      └─► Herbivore population
                                            └─► Predator food supply
                                                  └─► Predator population
```

**Weather events and their effects:**

| Event | Triggers | Effect on ecosystem |
|-------|----------|---------------------|
| **Rain** | High humidity | Soil moisture rises, plants grow faster, rivers fill |
| **Drought** | Low humidity + high temperature | Soil dries, plants die, herbivores starve, predators collapse |
| **Flood** | Heavy rain + low elevation | Animals displaced, some drown, seeds spread further downstream |
| **Storm** | Low pressure system | Wind carries seeds long distances, some organisms take damage |
| **Snow / Cold snap** | Winter + low temperature | Animals burn more energy per tick just to stay warm |
| **Heatwave** | Summer + high pressure | Water evaporates faster, animals reduce movement to conserve energy |

**Pressure systems:**
Weather has momentum — high pressure moves across the map bringing dry sunny conditions, low pressure bringing storms. Weather cannot flip randomly each tick; it transitions gradually based on the current pressure state.

**Terrain interactions:**
- Mountains block incoming rain (rain shadow — dry side on the other face)
- Rivers rise faster after heavy rain, flood low-elevation cells first
- Forests slow evaporation, keeping soil moist longer
- Open desert amplifies temperature swings between day and night

### Long-term — Simulation Infrastructure

| Feature | Description |
|---------|-------------|
| **Config file** | YAML/JSON config to tune parameters without touching code; swap biome presets instantly |
| **Save/load** | Serialize simulation state to resume runs or compare snapshots |
| **Headless mode** | Run without visualization for batch parameter experiments |
| **Statistics dashboard** | Extinction events, population cycles, biodiversity index, average lifespan per species |

---

## Suggested Build Order

```
1. Agent-based refactor + per-individual traits
2. Sensory system + decision-making movement
3. Combat probability + gestation & parental care
4. Sexual reproduction + aging + energy decay
5. Seasons + terrain
6. Genetics & natural selection
7. Food web + social behaviour + disease
8. Weather + water flow + biomes
9. Procedural maps + config + save/load + stats dashboard
```
