"""
Board representation and operations for Gomoku.

This module defines the board structure, player representation,
and basic board operations.
"""

from enum import Enum
from typing import List, Optional, Tuple


class Player(Enum):
    """Enumeration of player types."""
    
    NONE = 0
    BLACK = 1
    WHITE = 2
    
    def __str__(self) -> str:
        """Return string representation of the player."""
        if self == Player.BLACK:
            return "Black"
        elif self == Player.WHITE:
            return "White"
        return "None"
    
    def opposite(self) -> "Player":
        """Return the opposite player."""
        if self == Player.BLACK:
            return Player.WHITE
        elif self == Player.WHITE:
            return Player.BLACK
        return Player.NONE


class Board:
    """
    Represents a Gomoku game board.
    
    The board is a square grid where players place stones.
    Default size is 15x15, but can be configured.
    """
    
    def __init__(self, size: int = 15) -> None:
        """
        Initialize a new board.
        
        Args:
            size: The size of the board (default: 15)
        """
        if size < 5:
            raise ValueError("Board size must be at least 5")
        if size > 25:
            raise ValueError("Board size must be at most 25")
            
        self.size = size
        self._grid: List[List[Player]] = [
            [Player.NONE for _ in range(size)] for _ in range(size)
        ]
    
    def is_valid_position(self, row: int, col: int) -> bool:
        """
        Check if a position is within board boundaries.
        
        Args:
            row: Row index
            col: Column index
            
        Returns:
            True if position is valid, False otherwise
        """
        return 0 <= row < self.size and 0 <= col < self.size
    
    def is_empty(self, row: int, col: int) -> bool:
        """
        Check if a position is empty.
        
        Args:
            row: Row index
            col: Column index
            
        Returns:
            True if position is empty, False otherwise
        """
        if not self.is_valid_position(row, col):
            return False
        return self._grid[row][col] == Player.NONE
    
    def get(self, row: int, col: int) -> Player:
        """
        Get the player at a position.
        
        Args:
            row: Row index
            col: Column index
            
        Returns:
            The player at the position, or Player.NONE if empty
        """
        if not self.is_valid_position(row, col):
            return Player.NONE
        return self._grid[row][col]
    
    def set(self, row: int, col: int, player: Player) -> None:
        """
        Set a player at a position.
        
        Args:
            row: Row index
            col: Column index
            player: The player to set
        """
        if not self.is_valid_position(row, col):
            raise ValueError(f"Invalid position: ({row}, {col})")
        self._grid[row][col] = player
    
    def clear(self, row: int, col: int) -> None:
        """
        Clear a position on the board.
        
        Args:
            row: Row index
            col: Column index
        """
        self.set(row, col, Player.NONE)
    
    def reset(self) -> None:
        """Reset the board to empty state."""
        self._grid = [
            [Player.NONE for _ in range(self.size)] for _ in range(self.size)
        ]
    
    def count_stones(self) -> Tuple[int, int]:
        """
        Count the number of stones for each player.
        
        Returns:
            A tuple of (black_count, white_count)
        """
        black_count = 0
        white_count = 0
        
        for row in self._grid:
            for cell in row:
                if cell == Player.BLACK:
                    black_count += 1
                elif cell == Player.WHITE:
                    white_count += 1
        
        return black_count, white_count
    
    def is_full(self) -> bool:
        """
        Check if the board is full.
        
        Returns:
            True if all positions are occupied, False otherwise
        """
        for row in self._grid:
            for cell in row:
                if cell == Player.NONE:
                    return False
        return True
    
    def to_list(self) -> List[List[int]]:
        """
        Convert the board to a 2D list of integers.
        
        Returns:
            A 2D list where 0=empty, 1=black, 2=white
        """
        return [[cell.value for cell in row] for row in self._grid]
    
    def from_list(self, grid: List[List[int]]) -> None:
        """
        Load the board from a 2D list of integers.
        
        Args:
            grid: A 2D list where 0=empty, 1=black, 2=white
        """
        if len(grid) != self.size:
            raise ValueError(f"Grid size mismatch: expected {self.size}, got {len(grid)}")
        
        for i, row in enumerate(grid):
            if len(row) != self.size:
                raise ValueError(f"Row {i} size mismatch: expected {self.size}, got {len(row)}")
            for j, value in enumerate(row):
                if value < 0 or value > 2:
                    raise ValueError(f"Invalid cell value at ({i}, {j}): {value}")
                self._grid[i][j] = Player(value)
    
    def __str__(self) -> str:
        """Return a string representation of the board."""
        lines = []
        
        # Column headers
        header = "   " + " ".join(f"{i:2}" for i in range(self.size))
        lines.append(header)
        lines.append("  +" + "-" * (self.size * 3 - 1) + "+")
        
        # Board rows
        for i, row in enumerate(self._grid):
            cells = []
            for cell in row:
                if cell == Player.BLACK:
                    cells.append("●")
                elif cell == Player.WHITE:
                    cells.append("○")
                else:
                    cells.append("·")
            
            line = f"{i:2}|" + "  ".join(cells) + "|"
            lines.append(line)
        
        lines.append("  +" + "-" * (self.size * 3 - 1) + "+")
        
        return "\n".join(lines)
