# Gomoku Engine Architecture

## Overview

The Gomoku engine is designed with clear separation of concerns and modular architecture. Each module has a specific responsibility and well-defined boundaries.

## Module Structure

### Core Modules

#### `board.py` - Board Representation
- **Responsibility**: Board data structure and basic operations
- **Key Classes**:
  - `Player`: Enum for player types (BLACK, WHITE, NONE)
  - `Board`: 2D grid representation with validation and queries
- **Features**:
  - Configurable board size (5-25, default 15)
  - Position validation
  - Cell operations (get, set, clear)
  - Serialization (to/from list)
  - Visual representation

#### `state.py` - Game State Management
- **Responsibility**: Track complete game state with history
- **Key Classes**:
  - `Move`: Immutable move representation
  - `GameState`: Complete game state container
- **Features**:
  - Move history tracking
  - Undo/redo stacks
  - Current player tracking
  - Winner/draw state
  - Game metadata (mode, difficulty, etc.)
  - Serialization support

#### `engine.py` - Game Logic
- **Responsibility**: Core game rules and validation
- **Key Classes**:
  - `GameEngine`: Main game logic processor
- **Features**:
  - Move validation
  - Win detection (5 in a row, all directions)
  - Draw detection (full board)
  - Turn management
  - Undo/redo coordination
  - Valid move enumeration

#### `persistence.py` - Save/Load
- **Responsibility**: Game state persistence
- **Key Functions**:
  - `save_game()`: Save to JSON file
  - `load_game()`: Load from JSON file
  - `save_game_string()`: Serialize to JSON string
  - `load_game_string()`: Deserialize from JSON string
- **Features**:
  - Full game state serialization
  - Version tracking for compatibility
  - Pretty-printed JSON output

#### `players.py` - Player Controllers
- **Responsibility**: Player move generation
- **Key Classes**:
  - `PlayerController`: Abstract base class
  - `HumanPlayerController`: UI-driven player
  - `AIPlayerController`: AI player (placeholder)
- **Features**:
  - Pluggable player architecture
  - Human player with pending move queue
  - AI with difficulty levels (easy, medium, hard)
  - Strategic move selection (proximity-based)

#### `modes.py` - Game Mode Management
- **Responsibility**: Orchestrate game flow and player coordination
- **Key Classes**:
  - `PlayerType`: Enum for player types
  - `GameMode`: Enum for game modes (PVP, PVE, EVE)
  - `GameModeManager`: High-level game coordinator
- **Features**:
  - Game mode setup (PvP, PvE, EvE)
  - Turn progression
  - Controller management
  - State loading with controller reconstruction
  - Result reporting

## Data Flow

```
┌─────────────────┐
│  GameModeManager│  (Orchestration)
└────────┬────────┘
         │
    ┌────┴──────┬─────────────┐
    ▼           ▼             ▼
┌────────┐  ┌──────────┐  ┌──────────┐
│GameEngine│ │GameState │  │Players   │
└────────┘  └──────────┘  └──────────┘
    │            │              │
    └────────┬───┴──────────────┘
             ▼
        ┌─────────┐
        │  Board  │
        └─────────┘
```

### Typical Game Flow

1. **Initialization**
   - `GameModeManager` created
   - `setup_game()` called with mode and settings
   - Controllers instantiated based on player types
   - `GameState` and `GameEngine` initialized

2. **Turn Execution**
   - Manager checks current player type
   - For human: wait for `make_move()` call from UI
   - For AI: call `request_ai_move()` to get AI move
   - Engine validates and applies move
   - Win/draw detection triggered
   - Turn switches if game continues

3. **Undo/Redo**
   - Manager delegates to engine
   - Engine delegates to state
   - State updates board and history stacks
   - Engine re-checks win conditions for redo

4. **Persistence**
   - State serialized to dictionary
   - Dictionary saved as JSON with version
   - Loading reverses process
   - Manager reconstructs controllers from metadata

## Design Patterns

### Separation of Concerns
- **Board**: Pure data structure
- **State**: State management and history
- **Engine**: Business logic and rules
- **Players**: Move generation strategies
- **Manager**: High-level coordination

### Strategy Pattern
- `PlayerController` as strategy interface
- Different implementations for human/AI
- Easy to add new player types

### Command Pattern
- `Move` as immutable command
- History stack for undo/redo
- Reversible operations

### Facade Pattern
- `GameModeManager` provides simple API
- Hides complexity of multiple components
- Single entry point for game operations

## Extension Points

### Adding New Player Types
1. Implement `PlayerController` interface
2. Add new controller to `GameModeManager.setup_game()`
3. Update metadata handling in `load_state()`

### Adding New Game Modes
1. Add enum value to `GameMode`
2. Add setup logic in `GameModeManager.setup_game()`
3. Update mode string mapping in `load_state()`

### Improving AI
1. Enhance `AIPlayerController.get_move()`
2. Implement minimax, MCTS, or neural network
3. Keep interface unchanged for compatibility

### Custom Rules
1. Extend `GameEngine` or create variant
2. Override `_check_win()` for different win conditions
3. Adjust `win_length` parameter

## Testing Strategy

### Unit Tests
- Each module tested independently
- Mock dependencies where needed
- Test edge cases and error conditions

### Integration Tests
- Test module interactions
- Verify data flow between components
- Test complete game scenarios

### API Tests
- Test public API contracts
- Verify programmatic usage
- Test serialization roundtrips

## Performance Considerations

### Current Implementation
- Naive win detection: O(8n) per move
- No caching or optimization
- Suitable for 15x15 boards

### Potential Optimizations
- Cache win patterns
- Incremental win checking
- Zobrist hashing for board states
- Transposition tables for AI

## Future Enhancements

1. **Advanced AI**
   - Minimax with alpha-beta pruning
   - Monte Carlo Tree Search
   - Neural network evaluation

2. **Rule Variants**
   - Pro rules (swap after first move)
   - Long pro (swap-2 rule)
   - Renju rules with forbidden moves

3. **Analysis Tools**
   - Move suggestion
   - Position evaluation
   - Game review and replay

4. **Network Play**
   - Client-server architecture
   - Real-time synchronization
   - Matchmaking and ranking

5. **UI Integration**
   - Web interface
   - Desktop application
   - Mobile support
