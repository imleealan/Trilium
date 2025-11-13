"""
Gomoku game engine with support for human and AI players.

This package provides a complete Gomoku (Five in a Row) implementation
with move validation, win detection, undo/redo, and game persistence.
"""

from gomoku.board import Board, Player
from gomoku.engine import GameEngine
from gomoku.state import GameState, Move
from gomoku.persistence import save_game, load_game
from gomoku.modes import GameModeManager, GameMode, PlayerType

__version__ = "0.1.0"

__all__ = [
    "Board",
    "Player",
    "GameEngine",
    "GameState",
    "Move",
    "save_game",
    "load_game",
    "GameModeManager",
    "GameMode",
    "PlayerType",
]
