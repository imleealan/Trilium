"""
JSON-based persistence for game state.

This module provides functions to save and load game state to/from JSON files.
"""

import json
from pathlib import Path
from typing import Union

from gomoku.state import GameState


def save_game(state: GameState, filepath: Union[str, Path]) -> None:
    """
    Save game state to a JSON file.
    
    Args:
        state: The game state to save
        filepath: Path to the output file
    """
    filepath = Path(filepath)
    
    # Convert state to dictionary
    data = state.to_dict()
    
    # Add version information for future compatibility
    data["_version"] = "0.1.0"
    
    # Write to file with pretty formatting
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def load_game(filepath: Union[str, Path]) -> GameState:
    """
    Load game state from a JSON file.
    
    Args:
        filepath: Path to the input file
        
    Returns:
        The loaded game state
        
    Raises:
        FileNotFoundError: If the file doesn't exist
        json.JSONDecodeError: If the file is not valid JSON
        ValueError: If the data format is invalid
    """
    filepath = Path(filepath)
    
    if not filepath.exists():
        raise FileNotFoundError(f"Game file not found: {filepath}")
    
    # Read from file
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Check version (for future compatibility)
    version = data.get("_version", "0.1.0")
    
    # Remove version field before passing to GameState
    if "_version" in data:
        del data["_version"]
    
    # Create and return game state
    return GameState.from_dict(data)


def save_game_string(state: GameState) -> str:
    """
    Convert game state to a JSON string.
    
    Args:
        state: The game state to convert
        
    Returns:
        JSON string representation of the game state
    """
    data = state.to_dict()
    data["_version"] = "0.1.0"
    return json.dumps(data, indent=2, ensure_ascii=False)


def load_game_string(json_string: str) -> GameState:
    """
    Load game state from a JSON string.
    
    Args:
        json_string: JSON string containing game state
        
    Returns:
        The loaded game state
        
    Raises:
        json.JSONDecodeError: If the string is not valid JSON
        ValueError: If the data format is invalid
    """
    data = json.loads(json_string)
    
    # Remove version field if present
    if "_version" in data:
        del data["_version"]
    
    return GameState.from_dict(data)
