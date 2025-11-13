"""
Main entry point for the Gomoku module.

This module allows running Gomoku as a command-line application
using: python -m gomoku
"""

import sys
from typing import Optional

from gomoku.board import Player
from gomoku.modes import GameModeManager, GameMode


def print_banner() -> None:
    """Print the game banner."""
    print("=" * 60)
    print("                    GOMOKU ENGINE")
    print("                  (Five in a Row)")
    print("=" * 60)
    print()


def print_help() -> None:
    """Print help information."""
    print("Commands:")
    print("  <row> <col>  - Make a move at the specified position")
    print("  undo         - Undo the last move")
    print("  redo         - Redo the last undone move")
    print("  show         - Show the current board")
    print("  save <file>  - Save the game to a file")
    print("  load <file>  - Load a game from a file")
    print("  reset        - Reset the game")
    print("  help         - Show this help message")
    print("  quit         - Exit the game")
    print()


def get_game_mode() -> GameMode:
    """
    Prompt user to select a game mode.
    
    Returns:
        Selected game mode
    """
    print("Select game mode:")
    print("  1. Player vs Player")
    print("  2. Player vs AI")
    print("  3. AI vs AI")
    
    while True:
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == "1":
            return GameMode.PVP
        elif choice == "2":
            return GameMode.PVE
        elif choice == "3":
            return GameMode.EVE
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def get_ai_difficulty() -> str:
    """
    Prompt user to select AI difficulty.
    
    Returns:
        Selected difficulty level
    """
    print("\nSelect AI difficulty:")
    print("  1. Easy")
    print("  2. Medium")
    print("  3. Hard")
    
    while True:
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == "1":
            return "easy"
        elif choice == "2":
            return "medium"
        elif choice == "3":
            return "hard"
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def main() -> int:
    """
    Main entry point for the CLI application.
    
    Returns:
        Exit code (0 for success)
    """
    print_banner()
    
    print("Gomoku engine initialized successfully!")
    print()
    
    # Setup game
    mode = get_game_mode()
    
    ai_difficulty = "medium"
    if mode in [GameMode.PVE, GameMode.EVE]:
        ai_difficulty = get_ai_difficulty()
    
    manager = GameModeManager()
    manager.setup_game(mode, ai_difficulty)
    
    print("\nGame started!")
    print(f"Mode: {mode.value.upper()}")
    if mode != GameMode.PVP:
        print(f"AI Difficulty: {ai_difficulty}")
    print()
    
    print_help()
    
    # Show initial board
    print(manager.state.board)
    print()
    
    # Game loop
    while True:
        # Check if game is over
        if manager.state.is_game_over:
            result = manager.get_game_result()
            print(f"\n{'=' * 60}")
            print(f"GAME OVER: {result}")
            print(f"{'=' * 60}\n")
            
            choice = input("Start a new game? (y/n): ").strip().lower()
            if choice == 'y':
                manager.reset_game()
                print("\nNew game started!")
                print(manager.state.board)
                print()
            else:
                break
        
        # Handle AI turn
        if manager.is_ai_turn():
            print(f"{manager.state.current_player}'s turn (AI)...")
            if manager.request_ai_move():
                print(manager.state.board)
                print()
            else:
                print("AI could not make a move.")
            continue
        
        # Human turn
        print(f"{manager.state.current_player}'s turn")
        command = input("> ").strip().lower()
        
        if not command:
            continue
        
        parts = command.split()
        cmd = parts[0]
        
        if cmd == "quit" or cmd == "exit":
            print("\nThanks for playing!")
            break
        
        elif cmd == "help":
            print()
            print_help()
        
        elif cmd == "show":
            print()
            print(manager.state.board)
            print()
        
        elif cmd == "undo":
            if manager.undo():
                print("\nMove undone.")
                print(manager.state.board)
                print()
            else:
                print("\nNothing to undo.")
        
        elif cmd == "redo":
            if manager.redo():
                print("\nMove redone.")
                print(manager.state.board)
                print()
            else:
                print("\nNothing to redo.")
        
        elif cmd == "reset":
            manager.reset_game()
            print("\nGame reset.")
            print(manager.state.board)
            print()
        
        elif cmd == "save":
            if len(parts) < 2:
                print("\nUsage: save <filename>")
            else:
                filename = parts[1]
                try:
                    from gomoku.persistence import save_game
                    save_game(manager.state, filename)
                    print(f"\nGame saved to {filename}")
                except Exception as e:
                    print(f"\nError saving game: {e}")
        
        elif cmd == "load":
            if len(parts) < 2:
                print("\nUsage: load <filename>")
            else:
                filename = parts[1]
                try:
                    from gomoku.persistence import load_game
                    state = load_game(filename)
                    manager.load_state(state)
                    print(f"\nGame loaded from {filename}")
                    print(manager.state.board)
                    print()
                except Exception as e:
                    print(f"\nError loading game: {e}")
        
        elif cmd.isdigit() and len(parts) == 2 and parts[1].isdigit():
            # Move command: <row> <col>
            row = int(parts[0])
            col = int(parts[1])
            
            if manager.make_move(row, col):
                print()
                print(manager.state.board)
                print()
            else:
                print("\nInvalid move. Try again.")
        
        else:
            print(f"\nUnknown command: {command}")
            print("Type 'help' for available commands.")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
