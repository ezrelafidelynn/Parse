"""
Combo State Machine
Main FSM engine for detecting fighting game combos with timing logic
"""

from typing import Optional, List
import time

from .state import State, ComboState
from .combo_definition import ComboDefinition, ComboFactory
from .input_buffer import InputBuffer


class ComboStateMachine:
    """
    Finite State Machine for detecting combo sequences.
    Implements Singleton Pattern to ensure single FSM instance.
    
    Features:
    - Timeout-based reset (default 1 second)
    - Multiple combo detection
    - Special move activation (Space held 2-3 seconds)
    - Real-time input tracking
    """
    
    _instance = None
    
    def __new__(cls, timeout: float = 1.0):
        """
        Ensure only one FSM instance exists (Singleton).
        
        Args:
            timeout: Maximum time between inputs before reset
        """
        if cls._instance is None:
            cls._instance = super(ComboStateMachine, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self, timeout: float = 1.0):
        """
        Initialize the state machine.
        
        Args:
            timeout: Maximum time between inputs before reset (seconds)
        """
        if self._initialized:
            return
        
        self.timeout = timeout
        self.current_state = State.IDLE
        self.input_buffer = InputBuffer(timeout=timeout)
        
        # Load all combo definitions
        combo_factory = ComboFactory()
        self.combos = combo_factory.get_all_combos()
        
        # Tracking variables
        self.active_combo: Optional[ComboState] = None
        self.last_combo_triggered: Optional[str] = None
        self.special_move_triggered: bool = False
        
        self._initialized = True
    
    def process_input(self, direction: str, timestamp: Optional[float] = None) -> str:
        """
        Process a single input and update FSM state.
        
        Args:
            direction: Input direction (→, ←, ↑, ↓, Space)
            timestamp: Optional timestamp (uses current time if not provided)
            
        Returns:
            Status message indicating result of processing
        """
        if timestamp is None:
            timestamp = time.time()
        
        # Validate input
        if direction not in ['→', '←', '↑', '↓', 'Space']:
            return f"Invalid input: {direction}"
        
        # Check for timeout before adding input
        if self._check_timeout(timestamp):
            self.reset()
            # Continue processing the input as start of new sequence
        
        # Add input to buffer (returns False if timeout occurred)
        self.input_buffer.add_input(direction, timestamp)
        
        # Get current sequence
        current_sequence = self.input_buffer.get_sequence()
        
        # Try to match a combo
        result = self._match_combo(current_sequence, timestamp)
        
        return result
    
    def _check_timeout(self, current_time: float) -> bool:
        """
        Check if timeout has occurred since last input.
        
        Args:
            current_time: Current timestamp
            
        Returns:
            True if timeout occurred, False otherwise
        """
        if self.input_buffer.last_input_time is None:
            return False
        
        time_delta = current_time - self.input_buffer.last_input_time
        return time_delta > self.timeout
    
    def _match_combo(self, sequence: List[str], timestamp: float) -> str:
        """
        Try to match the current sequence against all combos.
        
        Args:
            sequence: Current input sequence
            timestamp: Current timestamp
            
        Returns:
            Status message
        """
        # Check if we're in the middle of tracking a combo
        if self.current_state == State.TRACKING:
            return self._continue_tracking(sequence, timestamp)
        
        # Check for new combo matches
        for combo in self.combos:
            if combo.is_partial_match(sequence):
                # Check if combo is complete
                if combo.matches(sequence):
                    return self._trigger_combo(combo, timestamp)
                else:
                    # Continue tracking this combo
                    self.current_state = State.TRACKING
                    self.active_combo = ComboState(
                        combo.id, combo.name, combo.sequence, len(sequence)
                    )
                    return self._format_tracking_message(sequence)
        
        # No match found - but don't reset if it's just one input
        if len(sequence) == 1:
            self.current_state = State.TRACKING
            return self._format_tracking_message(sequence)
        
        # Invalid sequence - reset
        self.reset()
        return "Invalid sequence - reset to IDLE"
    
    def _continue_tracking(self, sequence: List[str], timestamp: float) -> str:
        """
        Continue tracking the current combo.
        
        Args:
            sequence: Current input sequence
            timestamp: Current timestamp
            
        Returns:
            Status message
        """
        # Check if any combo matches the current sequence
        for combo in self.combos:
            if combo.matches(sequence):
                return self._trigger_combo(combo, timestamp)
            elif combo.is_partial_match(sequence):
                # Update active combo
                self.active_combo = ComboState(
                    combo.id, combo.name, combo.sequence, len(sequence)
                )
                return self._format_tracking_message(sequence)
        
        # No valid continuation - reset
        self.reset()
        return "Invalid input - combo broken, reset to IDLE"
    
    def _trigger_combo(self, combo: ComboDefinition, timestamp: float) -> str:
        """
        Trigger a combo when fully matched.
        
        Args:
            combo: The matched combo
            timestamp: Current timestamp
            
        Returns:
            Combo trigger message
        """
        self.current_state = State.FINAL
        self.last_combo_triggered = combo.name
        
        # Check for special hold on Space
        hold_duration = self.input_buffer.check_hold_duration(timestamp)
        
        message = f"\n🔥 COMBO DETECTED: {combo.name}! 🔥"
        
        # Don't reset immediately - allow checking for special hold
        # User can call check_special_hold() after this
        
        return message
    
    def check_special_hold(self, current_time: Optional[float] = None) -> Optional[str]:
        """
        Check if Space is being held for special move (2-3 seconds).
        Should be called after a combo is triggered.
        
        Args:
            current_time: Current timestamp (uses time.time() if not provided)
            
        Returns:
            Special move message if activated, None otherwise
        """
        if current_time is None:
            current_time = time.time()
        
        if self.current_state != State.FINAL:
            return None
        
        if self.input_buffer.is_special_hold_active(current_time):
            self.current_state = State.SPECIAL
            self.special_move_triggered = True
            special_name = f"MEGA {self.last_combo_triggered}".upper()
            message = f"\n✨ SPECIAL MOVE: {special_name}! ✨"
            self.reset()
            return message
        
        return None
    
    def reset(self) -> None:
        """Reset the FSM to initial state."""
        self.current_state = State.IDLE
        self.input_buffer.clear()
        self.active_combo = None
        self.special_move_triggered = False
    
    def get_state_info(self) -> dict:
        """
        Get comprehensive state information.
        
        Returns:
            Dictionary containing current state information
        """
        return {
            'state': self.current_state.name,
            'buffer': self.input_buffer.get_sequence(),
            'buffer_size': self.input_buffer.size(),
            'active_combo': str(self.active_combo) if self.active_combo else None,
            'last_combo': self.last_combo_triggered,
            'special_triggered': self.special_move_triggered,
            'timeout': self.timeout
        }
    
    def _format_tracking_message(self, sequence: List[str]) -> str:
        """
        Format a tracking status message.
        
        Args:
            sequence: Current input sequence
            
        Returns:
            Formatted status message
        """
        # Find potential combos
        potential_combos = []
        for combo in self.combos:
            if combo.is_partial_match(sequence):
                potential_combos.append(combo.name)
        
        sequence_str = ' '.join(sequence)
        time_info = ""
        
        if self.input_buffer.size() >= 2:
            delta = self.input_buffer.get_last_time_delta()
            if delta is not None:
                time_info = f" (Δt={delta:.3f}s)"
        
        potential_str = ", ".join(potential_combos[:3])  # Show max 3
        if len(potential_combos) > 3:
            potential_str += f" +{len(potential_combos)-3} more"
        
        return (f"State: TRACKING | Buffer: [{sequence_str}]{time_info}\n"
                f"Potential: {potential_str}")
    
    def __str__(self) -> str:
        """String representation of the FSM."""
        return f"ComboStateMachine(state={self.current_state.name}, buffer_size={self.input_buffer.size()})"
    
    def __repr__(self) -> str:
        """Detailed representation of the FSM."""
        return (f"ComboStateMachine(state={self.current_state.name}, "
                f"combos={len(self.combos)}, timeout={self.timeout})")
