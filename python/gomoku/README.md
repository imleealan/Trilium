# Gomoku Engine

A Python-based Gomoku (Five in a Row) game engine with support for human and AI players.

## Features

- Configurable board size (default 15x15)
- Move validation and turn rotation
- Win/draw detection (five in a row)
- Undo/redo support via history stacks
- JSON-based save/load for game persistence
- Game mode management for different player types
- Type hints and comprehensive docstrings

## Installation

```bash
cd python/gomoku
pip install -e .
```

## Usage

### Run as module

```bash
python -m gomoku
```

### Programmatic usage

```python
from gomoku.engine import GameEngine
from gomoku.state import GameState

# Create a new game
engine = GameEngine()
state = GameState()

# Make moves
engine.make_move(state, 7, 7)  # Center position
engine.make_move(state, 8, 8)

# Undo last move
engine.undo(state)

# Save game state
from gomoku.persistence import save_game
save_game(state, "my_game.json")

# Load game state
from gomoku.persistence import load_game
state = load_game("my_game.json")
```

## Project Structure

```
python/gomoku/
├── src/
│   └── gomoku/
│       ├── __init__.py
│       ├── __main__.py
│       ├── board.py           # Board representation and operations
│       ├── engine.py          # Core game logic and move validation
│       ├── state.py           # Game state with undo/redo
│       ├── persistence.py     # JSON save/load helpers
│       ├── modes.py           # Game mode manager
│       └── players.py         # Player controllers (human/AI)
├── pyproject.toml
└── README.md
```

## License

MIT
