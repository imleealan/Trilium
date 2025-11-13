"""
Player controllers for human and AI players.

This module defines the player controller interface and implementations
for different player types (human and AI placeholder).
"""

import random
from abc import ABC, abstractmethod
from typing import Tuple, Optional

from gomoku.state import GameState
from gomoku.engine import GameEngine


class PlayerController(ABC):
    """
    Abstract base class for player controllers.
    
    A player controller is responsible for determining the next move
    for a player (human or AI).
    """
    
    @abstractmethod
    def get_move(self, state: GameState, engine: GameEngine) -> Optional[Tuple[int, int]]:
        """
        Get the next move from this player.
        
        Args:
            state: Current game state
            engine: Game engine for validation
            
        Returns:
            A tuple of (row, col) for the move, or None if no move available
        """
        pass


class HumanPlayerController(PlayerController):
    """
    Controller for human players.
    
    This controller requires external input to determine moves,
    typically from a UI or command-line interface.
    """
    
    def __init__(self) -> None:
        """Initialize the human player controller."""
        self._pending_move: Optional[Tuple[int, int]] = None
    
    def set_move(self, row: int, col: int) -> None:
        """
        Set the next move for the human player.
        
        This should be called by the UI/interface when the player
        selects a position.
        
        Args:
            row: Row index
            col: Column index
        """
        self._pending_move = (row, col)
    
    def get_move(self, state: GameState, engine: GameEngine) -> Optional[Tuple[int, int]]:
        """
        Get the next move from the human player.
        
        Args:
            state: Current game state
            engine: Game engine for validation
            
        Returns:
            A tuple of (row, col) for the move, or None if no move pending
        """
        move = self._pending_move
        self._pending_move = None
        return move
    
    def has_pending_move(self) -> bool:
        """
        Check if there's a pending move.
        
        Returns:
            True if a move has been set, False otherwise
        """
        return self._pending_move is not None


class AIPlayerController(PlayerController):
    """
    Controller for AI players.
    
    This is a placeholder implementation that makes random valid moves.
    In a production implementation, this would use minimax, Monte Carlo
    Tree Search, or a neural network.
    """
    
    def __init__(self, difficulty: str = "medium") -> None:
        """
        Initialize the AI player controller.
        
        Args:
            difficulty: AI difficulty level (easy, medium, hard)
        """
        self.difficulty = difficulty
    
    def get_move(self, state: GameState, engine: GameEngine) -> Optional[Tuple[int, int]]:
        """
        Get the next move from the AI player.
        
        Args:
            state: Current game state
            engine: Game engine for validation
            
        Returns:
            A tuple of (row, col) for the move, or None if no valid moves
        """
        valid_moves = engine.get_valid_moves(state)
        
        if not valid_moves:
            return None
        
        # Simple strategy based on difficulty
        if self.difficulty == "easy":
            # Easy: completely random
            return random.choice(valid_moves)
        
        elif self.difficulty == "medium":
            # Medium: prefer center and nearby moves
            return self._get_medium_move(state, valid_moves)
        
        else:  # hard
            # Hard: same as medium for now (placeholder)
            return self._get_medium_move(state, valid_moves)
    
    def _get_medium_move(
        self, state: GameState, valid_moves: list
    ) -> Tuple[int, int]:
        """
        Get a move using medium difficulty strategy.
        
        Prefers moves near the center or near existing stones.
        
        Args:
            state: Current game state
            valid_moves: List of valid moves
            
        Returns:
            Selected move as (row, col) tuple
        """
        board_size = state.board.size
        center = board_size // 2
        
        # If board is empty, play near center
        if state.get_move_count() == 0:
            return (center, center)
        
        # If there are few moves, play near center
        if state.get_move_count() < 3:
            near_center = [
                (r, c) for r, c in valid_moves
                if abs(r - center) <= 2 and abs(c - center) <= 2
            ]
            if near_center:
                return random.choice(near_center)
        
        # Otherwise, play near existing stones
        scored_moves = []
        for row, col in valid_moves:
            score = self._score_position(state, row, col)
            scored_moves.append((score, (row, col)))
        
        # Sort by score and pick from top moves
        scored_moves.sort(reverse=True)
        top_moves = [move for score, move in scored_moves[:5]]
        
        return random.choice(top_moves)
    
    def _score_position(self, state: GameState, row: int, col: int) -> int:
        """
        Score a position based on proximity to existing stones.
        
        Args:
            state: Current game state
            row: Row index
            col: Column index
            
        Returns:
            Score for the position (higher is better)
        """
        score = 0
        
        # Check adjacent positions
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                
                check_row = row + dr
                check_col = col + dc
                
                if state.board.is_valid_position(check_row, check_col):
                    if not state.board.is_empty(check_row, check_col):
                        score += 1
        
        return score
