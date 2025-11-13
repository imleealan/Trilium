"""
Game state management with undo/redo support.

This module provides the GameState class that tracks the current game state,
move history, and supports undo/redo operations.
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any

from gomoku.board import Board, Player


@dataclass
class Move:
    """Represents a single move in the game."""
    
    row: int
    col: int
    player: Player
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert move to dictionary for serialization."""
        return {
            "row": self.row,
            "col": self.col,
            "player": self.player.value
        }
    
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Move":
        """Create move from dictionary."""
        return Move(
            row=data["row"],
            col=data["col"],
            player=Player(data["player"])
        )


class GameState:
    """
    Manages the complete state of a Gomoku game.
    
    This class tracks the board state, current player, move history,
    and provides undo/redo functionality.
    """
    
    def __init__(self, board_size: int = 15) -> None:
        """
        Initialize a new game state.
        
        Args:
            board_size: The size of the board (default: 15)
        """
        self.board = Board(board_size)
        self.current_player = Player.BLACK
        self._move_history: List[Move] = []
        self._redo_stack: List[Move] = []
        self._winner: Optional[Player] = None
        self._game_over = False
        
        # Metadata for game modes and AI
        self.metadata: Dict[str, Any] = {
            "mode": "pvp",  # pvp, pve, eve
            "ai_difficulty": "medium",  # easy, medium, hard
            "player_black_type": "human",  # human, ai
            "player_white_type": "human",  # human, ai
        }
    
    @property
    def move_history(self) -> List[Move]:
        """Get the move history (read-only)."""
        return self._move_history.copy()
    
    @property
    def winner(self) -> Optional[Player]:
        """Get the winner of the game, if any."""
        return self._winner
    
    @property
    def is_game_over(self) -> bool:
        """Check if the game is over."""
        return self._game_over
    
    def add_move(self, move: Move) -> None:
        """
        Add a move to the history.
        
        This is called by the engine after validating and applying a move.
        
        Args:
            move: The move to add
        """
        self._move_history.append(move)
        self._redo_stack.clear()  # Clear redo stack when new move is made
    
    def can_undo(self) -> bool:
        """Check if undo is possible."""
        return len(self._move_history) > 0
    
    def can_redo(self) -> bool:
        """Check if redo is possible."""
        return len(self._redo_stack) > 0
    
    def undo_move(self) -> Optional[Move]:
        """
        Remove the last move from history.
        
        Returns:
            The move that was undone, or None if no move to undo
        """
        if not self.can_undo():
            return None
        
        move = self._move_history.pop()
        self._redo_stack.append(move)
        
        # Clear the board position
        self.board.clear(move.row, move.col)
        
        # Switch back to the previous player
        self.current_player = move.player
        
        # Reset game over state
        self._winner = None
        self._game_over = False
        
        return move
    
    def redo_move(self) -> Optional[Move]:
        """
        Restore the last undone move.
        
        Returns:
            The move that was redone, or None if no move to redo
        """
        if not self.can_redo():
            return None
        
        move = self._redo_stack.pop()
        self._move_history.append(move)
        
        # Restore the board position
        self.board.set(move.row, move.col, move.player)
        
        # Switch to the next player
        self.current_player = move.player.opposite()
        
        return move
    
    def set_winner(self, player: Player) -> None:
        """
        Set the winner and mark game as over.
        
        Args:
            player: The winning player
        """
        self._winner = player
        self._game_over = True
    
    def set_draw(self) -> None:
        """Mark the game as a draw."""
        self._winner = None
        self._game_over = True
    
    def reset(self) -> None:
        """Reset the game state to initial conditions."""
        self.board.reset()
        self.current_player = Player.BLACK
        self._move_history.clear()
        self._redo_stack.clear()
        self._winner = None
        self._game_over = False
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert game state to dictionary for serialization.
        
        Returns:
            Dictionary representation of the game state
        """
        return {
            "board_size": self.board.size,
            "board": self.board.to_list(),
            "current_player": self.current_player.value,
            "move_history": [move.to_dict() for move in self._move_history],
            "winner": self._winner.value if self._winner else None,
            "game_over": self._game_over,
            "metadata": self.metadata.copy()
        }
    
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "GameState":
        """
        Create game state from dictionary.
        
        Args:
            data: Dictionary representation of game state
            
        Returns:
            New GameState instance
        """
        board_size = data.get("board_size", 15)
        state = GameState(board_size)
        
        # Restore board
        if "board" in data:
            state.board.from_list(data["board"])
        
        # Restore current player
        state.current_player = Player(data.get("current_player", Player.BLACK.value))
        
        # Restore move history
        if "move_history" in data:
            state._move_history = [
                Move.from_dict(move_data) for move_data in data["move_history"]
            ]
        
        # Restore winner and game over state
        winner_value = data.get("winner")
        if winner_value is not None:
            state._winner = Player(winner_value)
        
        state._game_over = data.get("game_over", False)
        
        # Restore metadata
        if "metadata" in data:
            state.metadata.update(data["metadata"])
        
        return state
    
    def get_last_move(self) -> Optional[Move]:
        """
        Get the last move made.
        
        Returns:
            The last move, or None if no moves have been made
        """
        if not self._move_history:
            return None
        return self._move_history[-1]
    
    def get_move_count(self) -> int:
        """
        Get the total number of moves made.
        
        Returns:
            The number of moves in the history
        """
        return len(self._move_history)
