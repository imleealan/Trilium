"""
Game mode management and player orchestration.

This module provides the GameModeManager class that handles different
game modes (PvP, PvE, EvE) and orchestrates turn progression.
"""

from enum import Enum
from typing import Optional

from gomoku.board import Player
from gomoku.state import GameState
from gomoku.engine import GameEngine
from gomoku.players import PlayerController, HumanPlayerController, AIPlayerController


class PlayerType(Enum):
    """Enumeration of player types."""
    
    HUMAN = "human"
    AI = "ai"


class GameMode(Enum):
    """Enumeration of game modes."""
    
    PVP = "pvp"  # Player vs Player
    PVE = "pve"  # Player vs AI
    EVE = "eve"  # AI vs AI


class GameModeManager:
    """
    Manages game modes and player controllers.
    
    This class is responsible for:
    - Setting up different game modes (PvP, PvE, EvE)
    - Managing player controllers for each player
    - Orchestrating turn progression
    - Coordinating moves between players and the game engine
    """
    
    def __init__(self) -> None:
        """Initialize the game mode manager."""
        self.engine = GameEngine()
        self.state = GameState()
        
        self._black_controller: Optional[PlayerController] = None
        self._white_controller: Optional[PlayerController] = None
        self._current_mode = GameMode.PVP
    
    def setup_game(
        self,
        mode: GameMode,
        ai_difficulty: str = "medium",
        board_size: int = 15
    ) -> None:
        """
        Setup a new game with the specified mode.
        
        Args:
            mode: The game mode to use
            ai_difficulty: AI difficulty level (easy, medium, hard)
            board_size: Size of the board (default: 15)
        """
        self.state = GameState(board_size)
        self._current_mode = mode
        
        # Update metadata
        self.state.metadata["mode"] = mode.value
        self.state.metadata["ai_difficulty"] = ai_difficulty
        
        # Setup player controllers based on mode
        if mode == GameMode.PVP:
            # Human vs Human
            self._black_controller = HumanPlayerController()
            self._white_controller = HumanPlayerController()
            self.state.metadata["player_black_type"] = "human"
            self.state.metadata["player_white_type"] = "human"
        
        elif mode == GameMode.PVE:
            # Human (Black) vs AI (White)
            self._black_controller = HumanPlayerController()
            self._white_controller = AIPlayerController(ai_difficulty)
            self.state.metadata["player_black_type"] = "human"
            self.state.metadata["player_white_type"] = "ai"
        
        elif mode == GameMode.EVE:
            # AI vs AI
            self._black_controller = AIPlayerController(ai_difficulty)
            self._white_controller = AIPlayerController(ai_difficulty)
            self.state.metadata["player_black_type"] = "ai"
            self.state.metadata["player_white_type"] = "ai"
    
    def get_current_controller(self) -> Optional[PlayerController]:
        """
        Get the controller for the current player.
        
        Returns:
            The player controller for the current player
        """
        if self.state.current_player == Player.BLACK:
            return self._black_controller
        elif self.state.current_player == Player.WHITE:
            return self._white_controller
        return None
    
    def make_move(self, row: int, col: int) -> bool:
        """
        Make a move for the current player.
        
        This is typically called for human players through the UI.
        
        Args:
            row: Row index
            col: Column index
            
        Returns:
            True if the move was successful, False otherwise
        """
        return self.engine.make_move(self.state, row, col)
    
    def request_ai_move(self) -> bool:
        """
        Request the current AI player to make a move.
        
        Returns:
            True if a move was made, False otherwise
        """
        controller = self.get_current_controller()
        
        if controller is None:
            return False
        
        # Only AI controllers should be used with this method
        if isinstance(controller, HumanPlayerController):
            return False
        
        move = controller.get_move(self.state, self.engine)
        
        if move is None:
            return False
        
        row, col = move
        return self.engine.make_move(self.state, row, col)
    
    def is_ai_turn(self) -> bool:
        """
        Check if it's currently an AI player's turn.
        
        Returns:
            True if the current player is AI, False otherwise
        """
        controller = self.get_current_controller()
        return isinstance(controller, AIPlayerController)
    
    def is_human_turn(self) -> bool:
        """
        Check if it's currently a human player's turn.
        
        Returns:
            True if the current player is human, False otherwise
        """
        controller = self.get_current_controller()
        return isinstance(controller, HumanPlayerController)
    
    def undo(self) -> bool:
        """
        Undo the last move.
        
        Returns:
            True if undo was successful, False otherwise
        """
        return self.engine.undo(self.state)
    
    def redo(self) -> bool:
        """
        Redo the last undone move.
        
        Returns:
            True if redo was successful, False otherwise
        """
        return self.engine.redo(self.state)
    
    def reset_game(self) -> None:
        """Reset the game to initial state."""
        self.engine.reset_game(self.state)
    
    def get_game_result(self) -> Optional[str]:
        """
        Get the game result as a string.
        
        Returns:
            A string describing the game result, or None if game is ongoing
        """
        if not self.state.is_game_over:
            return None
        
        if self.state.winner is None:
            return "Draw"
        
        return f"{self.state.winner} wins"
    
    def get_mode(self) -> GameMode:
        """
        Get the current game mode.
        
        Returns:
            The current game mode
        """
        return self._current_mode
    
    def load_state(self, state: GameState) -> None:
        """
        Load a game state and setup controllers based on metadata.
        
        Args:
            state: The game state to load
        """
        self.state = state
        
        # Extract mode and difficulty from metadata
        mode_str = state.metadata.get("mode", "pvp")
        ai_difficulty = state.metadata.get("ai_difficulty", "medium")
        
        # Map mode string to enum
        mode_map = {
            "pvp": GameMode.PVP,
            "pve": GameMode.PVE,
            "eve": GameMode.EVE,
        }
        self._current_mode = mode_map.get(mode_str, GameMode.PVP)
        
        # Setup controllers based on player types
        black_type = state.metadata.get("player_black_type", "human")
        white_type = state.metadata.get("player_white_type", "human")
        
        if black_type == "human":
            self._black_controller = HumanPlayerController()
        else:
            self._black_controller = AIPlayerController(ai_difficulty)
        
        if white_type == "human":
            self._white_controller = HumanPlayerController()
        else:
            self._white_controller = AIPlayerController(ai_difficulty)
