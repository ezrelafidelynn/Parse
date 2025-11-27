"""
Combo Definition Module
Defines all fighting game combos and their sequences
"""

from typing import List, Optional
from dataclasses import dataclass


@dataclass
class ComboDefinition:
    """
    Defines a single combo with its sequence and properties.
    Implements Factory Pattern for creating combo instances.
    """
    
    id: int
    name: str
    sequence: List[str]
    
    def __post_init__(self):
        """Validate combo definition after initialization."""
        if not self.sequence:
            raise ValueError(f"Combo {self.name} must have a non-empty sequence")
        if self.sequence[-1] != 'Space':
            raise ValueError(f"Combo {self.name} must end with 'Space'")
    
    @property
    def length(self) -> int:
        """Get the length of the combo sequence."""
        return len(self.sequence)
    
    @property
    def state_count(self) -> int:
        """Get the number of states required for this combo."""
        return len(self.sequence) + 1  # Including initial state
    
    def matches(self, input_sequence: List[str]) -> bool:
        """
        Check if the given input sequence matches this combo.
        
        Args:
            input_sequence: List of input characters to check
            
        Returns:
            True if the sequence matches, False otherwise
        """
        if len(input_sequence) != len(self.sequence):
            return False
        return input_sequence == self.sequence
    
    def get_next_expected(self, position: int) -> Optional[str]:
        """
        Get the expected input at the given position.
        
        Args:
            position: Current position in the sequence (0-indexed)
            
        Returns:
            Expected input character, or None if position is invalid
        """
        if 0 <= position < len(self.sequence):
            return self.sequence[position]
        return None
    
    def is_partial_match(self, input_sequence: List[str]) -> bool:
        """
        Check if the input sequence is a partial match (prefix) of this combo.
        
        Args:
            input_sequence: List of input characters to check
            
        Returns:
            True if it's a partial match, False otherwise
        """
        if len(input_sequence) > len(self.sequence):
            return False
        return self.sequence[:len(input_sequence)] == input_sequence
    
    def __str__(self) -> str:
        """String representation of the combo."""
        sequence_str = ' '.join(self.sequence)
        return f"{self.name}: {sequence_str}"
    
    def __repr__(self) -> str:
        """Detailed representation of the combo."""
        return f"ComboDefinition(id={self.id}, name='{self.name}', sequence={self.sequence})"


class ComboFactory:
    """
    Factory class for creating all combo definitions.
    Implements Singleton Pattern to ensure single source of truth.
    """
    
    _instance = None
    _combos: List[ComboDefinition] = None
    
    def __new__(cls):
        """Ensure only one instance exists (Singleton)."""
        if cls._instance is None:
            cls._instance = super(ComboFactory, cls).__new__(cls)
            cls._instance._initialize_combos()
        return cls._instance
    
    def _initialize_combos(self) -> None:
        """Initialize all combo definitions."""
        self._combos = [
            # Basic Combos (3-5 inputs)
            ComboDefinition(
                id=1,
                name="Hadoken",
                sequence=['→', '→', '→', 'Space']
            ),
            ComboDefinition(
                id=2,
                name="Shoryuken",
                sequence=['↑', '↓', '↑', '→', 'Space']
            ),
            ComboDefinition(
                id=3,
                name="Tatsumaki",
                sequence=['←', '→', '←', '→', 'Space']
            ),
            ComboDefinition(
                id=4,
                name="Dragon Punch",
                sequence=['↑', '↑', '↓', '→', 'Space']
            ),
            ComboDefinition(
                id=5,
                name="Hurricane Kick",
                sequence=['→', '↓', '→', '→', 'Space']
            ),
            
            # Advanced Combos (6-7 inputs)
            ComboDefinition(
                id=6,
                name="Giga Hadoken",
                sequence=['→', '→', '→', '↓', '↑', '→', 'Space']
            ),
            ComboDefinition(
                id=7,
                name="Ultra Shoryuken",
                sequence=['→', '→', '↓', '→', '↑', '↓', '→', 'Space']
            ),
            ComboDefinition(
                id=8,
                name="Mega Tatsumaki",
                sequence=['↑', '↑', '↓', '→', '→', '→', '→', 'Space']
            ),
            
            # Ultimate Combos (8+ inputs)
            ComboDefinition(
                id=9,
                name="Final Dragon Punch",
                sequence=['←', '↑', '→', '→', '↓', '↑', '→', 'Space']
            ),
            ComboDefinition(
                id=10,
                name="Ultimate Hurricane Kick",
                sequence=['→', '→', '↑', '↓', '→', '↑', '→', '→', 'Space']
            ),
        ]
    
    def get_all_combos(self) -> List[ComboDefinition]:
        """
        Get all combo definitions.
        
        Returns:
            List of all combo definitions
        """
        return self._combos.copy()
    
    def get_combo_by_id(self, combo_id: int) -> Optional[ComboDefinition]:
        """
        Get a combo by its ID.
        
        Args:
            combo_id: The combo ID to search for
            
        Returns:
            ComboDefinition if found, None otherwise
        """
        for combo in self._combos:
            if combo.id == combo_id:
                return combo
        return None
    
    def get_combo_by_name(self, name: str) -> Optional[ComboDefinition]:
        """
        Get a combo by its name.
        
        Args:
            name: The combo name to search for
            
        Returns:
            ComboDefinition if found, None otherwise
        """
        for combo in self._combos:
            if combo.name.lower() == name.lower():
                return combo
        return None
    
    def find_matching_combos(self, input_sequence: List[str]) -> List[ComboDefinition]:
        """
        Find all combos that could match the given input sequence.
        
        Args:
            input_sequence: List of input characters
            
        Returns:
            List of potentially matching combos
        """
        matching = []
        for combo in self._combos:
            if combo.is_partial_match(input_sequence):
                matching.append(combo)
        return matching
