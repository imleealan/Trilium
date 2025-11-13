#!/usr/bin/env python3
"""
Test script to verify the gomoku module initializes correctly
and the API works as expected.
"""

import sys
import json
from pathlib import Path

# Test imports
print("Testing imports...")
try:
    from gomoku import (
        Board, Player, GameEngine, GameState, Move,
        save_game, load_game, GameModeManager, GameMode, PlayerType
    )
    print("✓ All imports successful")
except ImportError as e:
    print(f"✗ Import failed: {e}")
    sys.exit(1)

# Test board creation
print("\nTesting board creation...")
try:
    board = Board()
    assert board.size == 15
    assert board.is_empty(7, 7)
    print("✓ Board creation successful")
except Exception as e:
    print(f"✗ Board creation failed: {e}")
    sys.exit(1)

# Test game state
print("\nTesting game state...")
try:
    state = GameState()
    assert state.current_player == Player.BLACK
    assert state.get_move_count() == 0
    assert not state.is_game_over
    print("✓ Game state successful")
except Exception as e:
    print(f"✗ Game state failed: {e}")
    sys.exit(1)

# Test game engine
print("\nTesting game engine...")
try:
    engine = GameEngine()
    state = GameState()
    
    # Make a move
    success = engine.make_move(state, 7, 7)
    assert success
    assert state.current_player == Player.WHITE
    assert state.get_move_count() == 1
    
    # Make another move
    success = engine.make_move(state, 8, 8)
    assert success
    assert state.current_player == Player.BLACK
    
    print("✓ Game engine moves successful")
except Exception as e:
    print(f"✗ Game engine failed: {e}")
    sys.exit(1)

# Test undo/redo
print("\nTesting undo/redo...")
try:
    engine = GameEngine()
    state = GameState()
    
    engine.make_move(state, 7, 7)
    engine.make_move(state, 8, 8)
    
    # Undo
    success = engine.undo(state)
    assert success
    assert state.get_move_count() == 1
    assert state.board.is_empty(8, 8)
    
    # Redo
    success = engine.redo(state)
    assert success
    assert state.get_move_count() == 2
    assert not state.board.is_empty(8, 8)
    
    print("✓ Undo/redo successful")
except Exception as e:
    print(f"✗ Undo/redo failed: {e}")
    sys.exit(1)

# Test persistence
print("\nTesting persistence...")
try:
    engine = GameEngine()
    state = GameState()
    
    engine.make_move(state, 7, 7)
    engine.make_move(state, 8, 8)
    
    # Save
    test_file = Path("/tmp/test_game.json")
    save_game(state, test_file)
    assert test_file.exists()
    
    # Load
    loaded_state = load_game(test_file)
    assert loaded_state.get_move_count() == 2
    assert loaded_state.board.get(7, 7) == Player.BLACK
    assert loaded_state.board.get(8, 8) == Player.WHITE
    
    # Clean up
    test_file.unlink()
    
    print("✓ Persistence successful")
except Exception as e:
    print(f"✗ Persistence failed: {e}")
    sys.exit(1)

# Test game mode manager
print("\nTesting game mode manager...")
try:
    manager = GameModeManager()
    manager.setup_game(GameMode.PVP)
    
    # Make moves
    success = manager.make_move(7, 7)
    assert success
    
    success = manager.make_move(8, 8)
    assert success
    
    # Test undo
    success = manager.undo()
    assert success
    
    print("✓ Game mode manager successful")
except Exception as e:
    print(f"✗ Game mode manager failed: {e}")
    sys.exit(1)

# Test AI mode
print("\nTesting AI mode...")
try:
    manager = GameModeManager()
    manager.setup_game(GameMode.PVE, ai_difficulty="medium")
    
    # Human move
    success = manager.make_move(7, 7)
    assert success
    
    # AI move
    assert manager.is_ai_turn()
    success = manager.request_ai_move()
    assert success
    
    print("✓ AI mode successful")
except Exception as e:
    print(f"✗ AI mode failed: {e}")
    sys.exit(1)

# Test win detection
print("\nTesting win detection...")
try:
    engine = GameEngine()
    state = GameState()
    
    # Create a horizontal win for BLACK
    for i in range(5):
        engine.make_move(state, 7, i)  # Black
        if i < 4:
            engine.make_move(state, 8, i)  # White
    
    assert state.is_game_over
    assert state.winner == Player.BLACK
    
    print("✓ Win detection successful")
except Exception as e:
    print(f"✗ Win detection failed: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("All tests passed! ✓")
print("The gomoku engine is working correctly.")
print("=" * 60)

sys.exit(0)
