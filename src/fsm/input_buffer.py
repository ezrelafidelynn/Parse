"""
Input Buffer Module
Manages timestamped input sequences with timing validation
"""

from typing import List, Tuple, Optional
from dataclasses import dataclass
import time


@dataclass
class TimestampedInput:
    """Represents a single input with its timestamp."""
    direction: str
    timestamp: float
    
    def __str__(self) -> str:
        return f"{self.direction}@{self.timestamp:.3f}s"


class InputBuffer:
    """
    Manages a buffer of timestamped inputs for combo detection.
    Handles timeout logic and special hold detection.
    """
    
    def __init__(self, timeout: float = 1.0):
        """
        Initialize the input buffer.
        
        Args:
            timeout: Maximum time between inputs before reset (seconds)
        """
        self.buffer: List[TimestampedInput] = []
        self.last_input_time: Optional[float] = None
        self.special_hold_start: Optional[float] = None
        self.timeout = timeout
    
    def add_input(self, direction: str, timestamp: float) -> bool:
        """
        Add an input to the buffer with timing validation.
        
        Args:
            direction: The direction input (→, ←, ↑, ↓, Space)
            timestamp: The timestamp of the input
            
        Returns:
            True if input was added, False if timeout occurred
        """
        # Check for timeout
        if self.last_input_time is not None:
            time_delta = timestamp - self.last_input_time
            if time_delta > self.timeout:
                self.clear()
                # Still add the current input as start of new sequence
                self._add_to_buffer(direction, timestamp)
                return False
        
        # Add the input
        self._add_to_buffer(direction, timestamp)
        return True
    
    def _add_to_buffer(self, direction: str, timestamp: float) -> None:
        """Internal method to add input to buffer."""
        self.buffer.append(TimestampedInput(direction, timestamp))
        self.last_input_time = timestamp
        
        # Track Space button for hold detection
        if direction == 'Space' and self.special_hold_start is None:
            self.special_hold_start = timestamp
    
    def get_sequence(self) -> List[str]:
        """
        Get the current input sequence without timestamps.
        
        Returns:
            List of direction strings
        """
        return [inp.direction for inp in self.buffer]
    
    def get_buffer_with_timestamps(self) -> List[TimestampedInput]:
        """
        Get the full buffer with timestamps.
        
        Returns:
            List of TimestampedInput objects
        """
        return self.buffer.copy()
    
    def clear(self) -> None:
        """Clear the input buffer and reset timing."""
        self.buffer.clear()
        self.last_input_time = None
        self.special_hold_start = None
    
    def get_last_time_delta(self) -> Optional[float]:
        """
        Get the time difference between the last two inputs.
        
        Returns:
            Time delta in seconds, or None if less than 2 inputs
        """
        if len(self.buffer) < 2:
            return None
        return self.buffer[-1].timestamp - self.buffer[-2].timestamp
    
    def check_hold_duration(self, current_time: float) -> Optional[float]:
        """
        Check if Space is being held and for how long.
        
        Args:
            current_time: Current timestamp
            
        Returns:
            Hold duration in seconds, or None if not holding Space
        """
        if self.special_hold_start is None:
            return None
        
        # Check if last input was Space
        if not self.buffer or self.buffer[-1].direction != 'Space':
            self.special_hold_start = None
            return None
        
        duration = current_time - self.special_hold_start
        return duration
    
    def is_special_hold_active(self, current_time: float) -> bool:
        """
        Check if special hold (2-3 seconds) is active.
        
        Args:
            current_time: Current timestamp
            
        Returns:
            True if Space held for 2-3 seconds, False otherwise
        """
        hold_duration = self.check_hold_duration(current_time)
        if hold_duration is None:
            return False
        return 2.0 <= hold_duration <= 3.0
    
    def size(self) -> int:
        """
        Get the number of inputs in the buffer.
        
        Returns:
            Number of inputs
        """
        return len(self.buffer)
    
    def is_empty(self) -> bool:
        """
        Check if the buffer is empty.
        
        Returns:
            True if empty, False otherwise
        """
        return len(self.buffer) == 0
    
    def get_buffer_summary(self) -> str:
        """
        Get a human-readable summary of the buffer.
        
        Returns:
            String representation of the buffer
        """
        if self.is_empty():
            return "Buffer: []"
        
        sequence = self.get_sequence()
        time_deltas = []
        
        for i in range(1, len(self.buffer)):
            delta = self.buffer[i].timestamp - self.buffer[i-1].timestamp
            time_deltas.append(f"Δt={delta:.3f}s")
        
        return f"Buffer: {sequence} | Timing: {time_deltas}"
    
    def __str__(self) -> str:
        """String representation of the buffer."""
        return f"InputBuffer(size={len(self.buffer)}, sequence={self.get_sequence()})"
    
    def __repr__(self) -> str:
        """Detailed representation of the buffer."""
        return f"InputBuffer(buffer={self.buffer}, timeout={self.timeout})"
