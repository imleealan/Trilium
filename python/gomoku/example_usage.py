#!/usr/bin/env python3
"""
Example usage of the Gomoku engine API.

This script demonstrates how to use the Gomoku engine programmatically.
"""

from gomoku import (
    GameEngine, GameState, GameModeManager, GameMode,
    save_game, load_game
)
from pathlib import Path


def example_basic_game():
    """Example: Basic game with manual moves."""
    print("=" * 60)
    print("Example 1: Basic Game")
    print("=" * 60)
    
    # Create engine and state
    engine = GameEngine()
    state = GameState()
    
    # Make some moves
    moves = [(7, 7), (8, 8), (7, 8), (8, 9), (7, 9)]
    
    for row, col in moves:
        success = engine.make_move(state, row, col)
        if success:
            print(f"Move at ({row}, {col}) by {state.move_history[-1].player}")
        else:
            print(f"Invalid move at ({row}, {col})")
    
    print(f"\nTotal moves: {state.get_move_count()}")
    print(f"Current player: {state.current_player}")
    print("\n" + str(state.board))
    print()


def example_undo_redo():
    """Example: Undo and redo functionality."""
    print("=" * 60)
    print("Example 2: Undo/Redo")
    print("=" * 60)
    
    engine = GameEngine()
    state = GameState()
    
    # Make moves
    engine.make_move(state, 7, 7)
    engine.make_move(state, 8, 8)
    engine.make_move(state, 7, 8)
    
    print(f"Moves before undo: {state.get_move_count()}")
    
    # Undo twice
    engine.undo(state)
    engine.undo(state)
    print(f"Moves after 2 undos: {state.get_move_count()}")
    
    # Redo once
    engine.redo(state)
    print(f"Moves after 1 redo: {state.get_move_count()}")
    print()


def example_persistence():
    """Example: Save and load game state."""
    print("=" * 60)
    print("Example 3: Save/Load")
    print("=" * 60)
    
    engine = GameEngine()
    state = GameState()
    
    # Make some moves
    engine.make_move(state, 7, 7)
    engine.make_move(state, 8, 8)
    engine.make_move(state, 7, 8)
    
    # Save game
    save_path = Path("/tmp/example_game.json")
    save_game(state, save_path)
    print(f"Game saved to {save_path}")
    print(f"Moves in saved game: {state.get_move_count()}")
    
    # Load game
    loaded_state = load_game(save_path)
    print(f"Game loaded from {save_path}")
    print(f"Moves in loaded game: {loaded_state.get_move_count()}")
    
    # Clean up
    save_path.unlink()
    print()


def example_game_modes():
    """Example: Using game mode manager."""
    print("=" * 60)
    print("Example 4: Game Mode Manager")
    print("=" * 60)
    
    manager = GameModeManager()
    
    # Setup PvE game
    manager.setup_game(GameMode.PVE, ai_difficulty="medium")
    print("Game mode: Player vs AI (Medium)")
    
    # Human makes a move
    manager.make_move(7, 7)
    print("Human played at (7, 7)")
    
    # AI makes a move
    if manager.is_ai_turn():
        manager.request_ai_move()
        last_move = manager.state.get_last_move()
        print(f"AI played at ({last_move.row}, {last_move.col})")
    
    print(f"\nTotal moves: {manager.state.get_move_count()}")
    print()


def example_win_detection():
    """Example: Win detection."""
    print("=" * 60)
    print("Example 5: Win Detection")
    print("=" * 60)
    
    engine = GameEngine()
    state = GameState()
    
    # Create a winning sequence (5 in a row)
    print("Creating a winning sequence for Black...")
    for i in range(5):
        engine.make_move(state, 7, i)  # Black horizontal
        if i < 4:
            engine.make_move(state, 8, i)  # White moves
    
    print(f"Game over: {state.is_game_over}")
    print(f"Winner: {state.winner}")
    print("\n" + str(state.board))
    print()


def example_metadata():
    """Example: Game metadata."""
    print("=" * 60)
    print("Example 6: Game Metadata")
    print("=" * 60)
    
    state = GameState()
    
    # Set custom metadata
    state.metadata["mode"] = "pve"
    state.metadata["ai_difficulty"] = "hard"
    state.metadata["custom_field"] = "custom_value"
    
    print("Metadata:")
    for key, value in state.metadata.items():
        print(f"  {key}: {value}")
    
    # Save and load to verify metadata persistence
    save_path = Path("/tmp/metadata_game.json")
    save_game(state, save_path)
    
    loaded_state = load_game(save_path)
    print("\nMetadata after load:")
    for key, value in loaded_state.metadata.items():
        print(f"  {key}: {value}")
    
    # Clean up
    save_path.unlink()
    print()


if __name__ == "__main__":
    print("\nGomoku Engine - Example Usage\n")
    
    example_basic_game()
    example_undo_redo()
    example_persistence()
    example_game_modes()
    example_win_detection()
    example_metadata()
    
    print("=" * 60)
    print("All examples completed successfully!")
    print("=" * 60)
