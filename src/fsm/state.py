"""
State definitions for the Finite State Machine
Implements State Pattern for combo detection
"""

from enum import Enum, auto
from typing import Optional


class State(Enum):
    """
    Base FSM states for combo detection.
    """
    IDLE = auto()           # No input or reset state
    TRACKING = auto()       # Currently tracking a potential combo
    FINAL = auto()          # Combo successfully matched
    SPECIAL = auto()        # Special move activated (Space held)
    ERROR = auto()          # Invalid input or timeout


class ComboState:
    """
    Represents the current state of combo tracking.
    Tracks progress through a specific combo sequence.
    """
    
    def __init__(self, combo_id: int, combo_name: str, sequence: list, position: int = 0):
        """
        Initialize a combo tracking state.
        
        Args:
            combo_id: Unique identifier for the combo
            combo_name: Name of the combo (e.g., "Hadoken")
            sequence: List of inputs in the combo
            position: Current position in the sequence (0-indexed)
        """
        self.combo_id = combo_id
        self.combo_name = combo_name
        self.sequence = sequence
        self.position = position
        self.state = State.IDLE
    
    def advance(self) -> None:
        """Advance to the next position in the sequence."""
        self.position += 1
        if self.position >= len(self.sequence):
            self.state = State.FINAL
        else:
            self.state = State.TRACKING
    
    def reset(self) -> None:
        """Reset the combo state to initial position."""
        self.position = 0
        self.state = State.IDLE
    
    def is_complete(self) -> bool:
        """
        Check if the combo sequence is complete.
        
        Returns:
            True if all inputs have been entered, False otherwise
        """
        return self.position >= len(self.sequence)
    
    def get_next_expected_input(self) -> Optional[str]:
        """
        Get the next expected input for this combo.
        
        Returns:
            The next expected input character, or None if complete
        """
        if self.position < len(self.sequence):
            return self.sequence[self.position]
        return None
    
    def matches_input(self, input_char: str) -> bool:
        """
        Check if the given input matches the expected input.
        
        Args:
            input_char: The input character to check
            
        Returns:
            True if input matches expected, False otherwise
        """
        expected = self.get_next_expected_input()
        return expected is not None and expected == input_char
    
    def get_progress(self) -> float:
        """
        Get the progress percentage of the combo.
        
        Returns:
            Progress as a percentage (0.0 to 1.0)
        """
        if len(self.sequence) == 0:
            return 0.0
        return self.position / len(self.sequence)
    
    def __str__(self) -> str:
        """String representation of the combo state."""
        return f"ComboState({self.combo_name}, {self.position}/{len(self.sequence)}, {self.state.name})"
    
    def __repr__(self) -> str:
        """Detailed representation of the combo state."""
        return (f"ComboState(id={self.combo_id}, name='{self.combo_name}', "
                f"position={self.position}/{len(self.sequence)}, state={self.state.name})")
