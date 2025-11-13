"""
Core game engine for Gomoku.

This module implements the game logic including move validation,
win detection, and turn management.
"""

from typing import Optional, Tuple, List

from gomoku.board import Board, Player
from gomoku.state import GameState, Move


class GameEngine:
    """
    Core game engine that enforces Gomoku rules.
    
    This class handles move validation, win detection (five in a row),
    draw detection, and provides undo/redo functionality.
    """
    
    def __init__(self, win_length: int = 5) -> None:
        """
        Initialize the game engine.
        
        Args:
            win_length: Number of stones in a row needed to win (default: 5)
        """
        if win_length < 3:
            raise ValueError("Win length must be at least 3")
        if win_length > 10:
            raise ValueError("Win length must be at most 10")
        
        self.win_length = win_length
    
    def is_valid_move(self, state: GameState, row: int, col: int) -> bool:
        """
        Check if a move is valid.
        
        A move is valid if:
        - The game is not over
        - The position is within board boundaries
        - The position is empty
        
        Args:
            state: Current game state
            row: Row index
            col: Column index
            
        Returns:
            True if the move is valid, False otherwise
        """
        if state.is_game_over:
            return False
        
        if not state.board.is_valid_position(row, col):
            return False
        
        return state.board.is_empty(row, col)
    
    def make_move(self, state: GameState, row: int, col: int) -> bool:
        """
        Make a move on the board.
        
        Args:
            state: Current game state
            row: Row index
            col: Column index
            
        Returns:
            True if the move was successful, False otherwise
        """
        if not self.is_valid_move(state, row, col):
            return False
        
        # Place the stone
        player = state.current_player
        state.board.set(row, col, player)
        
        # Record the move
        move = Move(row, col, player)
        state.add_move(move)
        
        # Check for win
        if self._check_win(state.board, row, col, player):
            state.set_winner(player)
        # Check for draw
        elif state.board.is_full():
            state.set_draw()
        else:
            # Switch to next player
            state.current_player = player.opposite()
        
        return True
    
    def undo(self, state: GameState) -> bool:
        """
        Undo the last move.
        
        Args:
            state: Current game state
            
        Returns:
            True if undo was successful, False otherwise
        """
        move = state.undo_move()
        return move is not None
    
    def redo(self, state: GameState) -> bool:
        """
        Redo the last undone move.
        
        Args:
            state: Current game state
            
        Returns:
            True if redo was successful, False otherwise
        """
        move = state.redo_move()
        
        # Need to check win/draw conditions again after redo
        if move is not None:
            if self._check_win(state.board, move.row, move.col, move.player):
                state.set_winner(move.player)
            elif state.board.is_full():
                state.set_draw()
        
        return move is not None
    
    def _check_win(self, board: Board, row: int, col: int, player: Player) -> bool:
        """
        Check if the last move resulted in a win.
        
        Args:
            board: The game board
            row: Row of the last move
            col: Column of the last move
            player: Player who made the last move
            
        Returns:
            True if the player won, False otherwise
        """
        # Check all four directions: horizontal, vertical, diagonal, anti-diagonal
        directions = [
            (0, 1),   # Horizontal
            (1, 0),   # Vertical
            (1, 1),   # Diagonal
            (1, -1),  # Anti-diagonal
        ]
        
        for dr, dc in directions:
            count = 1  # Count the stone just placed
            
            # Check in positive direction
            count += self._count_consecutive(board, row, col, dr, dc, player)
            
            # Check in negative direction
            count += self._count_consecutive(board, row, col, -dr, -dc, player)
            
            if count >= self.win_length:
                return True
        
        return False
    
    def _count_consecutive(
        self, board: Board, row: int, col: int, dr: int, dc: int, player: Player
    ) -> int:
        """
        Count consecutive stones in a direction.
        
        Args:
            board: The game board
            row: Starting row
            col: Starting column
            dr: Row direction
            dc: Column direction
            player: Player to count for
            
        Returns:
            Number of consecutive stones in the direction
        """
        count = 0
        current_row = row + dr
        current_col = col + dc
        
        while board.is_valid_position(current_row, current_col):
            if board.get(current_row, current_col) != player:
                break
            
            count += 1
            current_row += dr
            current_col += dc
        
        return count
    
    def get_winner(self, state: GameState) -> Optional[Player]:
        """
        Get the winner of the game.
        
        Args:
            state: Current game state
            
        Returns:
            The winning player, or None if no winner yet
        """
        return state.winner
    
    def is_draw(self, state: GameState) -> bool:
        """
        Check if the game is a draw.
        
        Args:
            state: Current game state
            
        Returns:
            True if the game is a draw, False otherwise
        """
        return state.is_game_over and state.winner is None
    
    def get_valid_moves(self, state: GameState) -> List[Tuple[int, int]]:
        """
        Get all valid moves for the current state.
        
        Args:
            state: Current game state
            
        Returns:
            List of (row, col) tuples representing valid moves
        """
        if state.is_game_over:
            return []
        
        valid_moves = []
        for row in range(state.board.size):
            for col in range(state.board.size):
                if state.board.is_empty(row, col):
                    valid_moves.append((row, col))
        
        return valid_moves
    
    def reset_game(self, state: GameState) -> None:
        """
        Reset the game to initial state.
        
        Args:
            state: Current game state
        """
        state.reset()
