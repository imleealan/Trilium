# Gomoku Engine - Quick Start Guide

## Installation

```bash
cd python/gomoku
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -e .
```

## Running the CLI

```bash
python -m gomoku
```

This will launch an interactive command-line interface where you can:
- Choose game mode (PvP, PvE, or EvE)
- Select AI difficulty (easy, medium, hard)
- Play games with undo/redo support
- Save and load games

## Programmatic Usage

### Basic Game

```python
from gomoku import GameEngine, GameState

engine = GameEngine()
state = GameState()

# Make moves
engine.make_move(state, 7, 7)  # Black at center
engine.make_move(state, 8, 8)  # White

# Check game state
print(f"Current player: {state.current_player}")
print(f"Move count: {state.get_move_count()}")
print(f"Game over: {state.is_game_over}")
```

### Undo/Redo

```python
from gomoku import GameEngine, GameState

engine = GameEngine()
state = GameState()

engine.make_move(state, 7, 7)
engine.make_move(state, 8, 8)

# Undo last move
engine.undo(state)
print(f"Moves after undo: {state.get_move_count()}")  # 1

# Redo the move
engine.redo(state)
print(f"Moves after redo: {state.get_move_count()}")  # 2
```

### Save and Load

```python
from gomoku import GameEngine, GameState, save_game, load_game

engine = GameEngine()
state = GameState()

# Play some moves
engine.make_move(state, 7, 7)
engine.make_move(state, 8, 8)

# Save game
save_game(state, "my_game.json")

# Load game later
loaded_state = load_game("my_game.json")
print(f"Loaded game with {loaded_state.get_move_count()} moves")
```

### Game Mode Manager

```python
from gomoku import GameModeManager, GameMode

# Create manager
manager = GameModeManager()

# Setup Player vs AI game
manager.setup_game(GameMode.PVE, ai_difficulty="medium")

# Human makes a move
manager.make_move(7, 7)

# AI makes a move
if manager.is_ai_turn():
    manager.request_ai_move()

# Check result
if manager.state.is_game_over:
    result = manager.get_game_result()
    print(f"Game over: {result}")
```

### Custom Board Size

```python
from gomoku import GameEngine, GameState

# Create a smaller board (e.g., 9x9)
state = GameState(board_size=9)
engine = GameEngine()

# Play as normal
engine.make_move(state, 4, 4)  # Center of 9x9 board
```

### Display Board

```python
from gomoku import GameState

state = GameState()
print(state.board)
```

Output:
```
   0  1  2  3  4  5  6  7  8  9 10 11 12 13 14
  +--------------------------------------------+
 0|·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·|
 1|·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·|
 ...
```

## API Reference

### Core Classes

- **`Board`**: Board data structure
- **`Player`**: Enum (BLACK, WHITE, NONE)
- **`GameState`**: Complete game state with history
- **`GameEngine`**: Game logic and rules
- **`Move`**: Immutable move representation
- **`GameModeManager`**: High-level game coordinator

### Key Methods

#### GameEngine
- `make_move(state, row, col)`: Make a move
- `undo(state)`: Undo last move
- `redo(state)`: Redo last undone move
- `is_valid_move(state, row, col)`: Check if move is valid
- `get_valid_moves(state)`: Get all valid moves
- `reset_game(state)`: Reset to initial state

#### GameState
- `can_undo()`: Check if undo is possible
- `can_redo()`: Check if redo is possible
- `get_move_count()`: Get number of moves
- `get_last_move()`: Get last move made
- `to_dict()`: Serialize to dictionary
- `from_dict(data)`: Deserialize from dictionary

#### GameModeManager
- `setup_game(mode, ai_difficulty, board_size)`: Setup new game
- `make_move(row, col)`: Make a move (for humans)
- `request_ai_move()`: Request AI to move
- `is_ai_turn()`: Check if AI's turn
- `is_human_turn()`: Check if human's turn
- `undo()`: Undo last move
- `redo()`: Redo last undone move
- `get_game_result()`: Get game result string

### Persistence
- `save_game(state, filepath)`: Save to JSON file
- `load_game(filepath)`: Load from JSON file
- `save_game_string(state)`: Serialize to JSON string
- `load_game_string(json_string)`: Deserialize from JSON string

## Examples

See `example_usage.py` for complete working examples of all features.

Run it with:
```bash
python example_usage.py
```

## Testing

Run the test suite:
```bash
python test_init.py
```

## Documentation

- **README.md**: Project overview
- **ARCHITECTURE.md**: Detailed architecture and design
- **QUICKSTART.md**: This file
