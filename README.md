
# Python Mini Games

A collection of small games, interactive simulations, and physics experiments built with Python.

## Projects

### 1. 3D Ball Physics (`3dgame.py`)
A simple 3D physics experiment built with Ursina. Features two moving spheres, gravity, friction, floor bouncing, and basic sphere collision.

**Dependency:** Ursina

### 2. Block Breaker (`block_game.py`)
A classic brick-breaking game built with Pygame.

Features:
- Paddle and ball mechanics
- Brick collision and destruction
- Lives and win/loss conditions
- Restart functionality

**Controls:**
- Left / Right Arrow — Move paddle
- R — Restart after winning or losing

**Dependency:** Pygame

### 3. Doodle Jump (`doodle_jump.py`)
An infinite vertical platform-jumping game. Jump between platforms, avoid falling, and increase your score.

**Controls:**
- Left / Right Arrow — Move
- R — Restart
- ESC — Quit

**Dependency:** Pygame

### 4. Doodle Jump Pro (`doodle_jump_2.py`)
An extended version of the Doodle Jump experiment featuring scrolling, progressive difficulty, and a combo system.

**Controls:**
- Left / Right Arrow — Move
- R — Restart
- ESC — Quit

**Dependency:** Pygame

### 5. Planet Gravity Simulation (`planets.py`)
A basic 2D gravitational simulation featuring a sun and planets. Demonstrates gravitational attraction, orbital motion, and trajectory trails.

**Dependency:** Pygame

### 6. Advanced Gravity Simulation (`planets_2.py`)
An interactive extension of the planetary gravity experiment. Supports creating celestial bodies, adding black holes, and adjusting simulation speed.

**Controls:**
- Left Mouse Button — Begin creating a planet; drag and release to set its initial velocity
- S — Enter sun creation mode; click to place a sun
- B — Create a black hole at the mouse position
- 1–4 — Change simulation speed

**Dependency:** Pygame

---

## Requirements

- Python 3.10 or newer recommended
- Pygame
- Ursina

## Installation

Clone the repository:

```bash
git clone https://github.com/ArnavSri2503/Python-Mini-Games.git
cd Python-Mini-Games
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Projects

Run any individual project:

```bash
python block_game.py
```

For example:

```bash
python planets.py
python planets_2.py
python doodle_jump.py
python doodle_jump_2.py
python 3dgame.py
```

Each script is independent and can be launched separately.

## Project Structure

```text
Python-Mini-Games/
├── README.md
├── requirements.txt
├── .gitignore
├── 3dgame.py
├── block_game.py
├── doodle_jump.py
├── doodle_jump_2.py
├── planets.py
└── planets_2.py
```
