"""
Main demonstration program for Finite State Machine (FSM)
Shows combo detection with timing logic
"""

import sys
import os
import time

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.fsm.combo_state_machine import ComboStateMachine
from src.fsm.combo_definition import ComboFactory


def parse_input(user_input: str) -> str:
    """
    Parse user input to internal direction format.
    Supports various input formats for convenience.
    
    Args:
        user_input: User input string
        
    Returns:
        Internal direction symbol or None if invalid
    """
    input_lower = user_input.strip().lower()
    
    # Input mapping for flexible input
    input_map = {
        # Right variations
        'right': '→', 'r': '→', '→': '→',
        # Left variations
        'left': '←', 'l': '←', '←': '←',
        # Up variations
        'up': '↑', 'u': '↑', '↑': '↑',
        # Down variations
        'down': '↓', 'd': '↓', '↓': '↓',
        # Space variations
        'space': 'Space', 's': 'Space', 'sp': 'Space'
    }
    
    return input_map.get(input_lower)


def format_buffer_display(buffer: list) -> str:
    """
    Format buffer contents for display.
    
    Args:
        buffer: List of input directions
        
    Returns:
        Formatted string representation
    """
    if not buffer:
        return "[]"
    
    # Replace Space with more readable format
    formatted = [inp if inp != 'Space' else 'Space' for inp in buffer]
    return "[" + ", ".join(formatted) + "]"


def print_header(title: str) -> None:
    """Print a formatted section header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def print_separator() -> None:
    """Print a separator line."""
    print("-" * 70)


def display_all_combos():
    """Display all available combos."""
    print_header("AVAILABLE COMBOS")
    
    factory = ComboFactory()
    combos = factory.get_all_combos()
    
    print(f"\n{'No':<4} {'Name':<25} {'Sequence':<40} {'Length':<6}")
    print_separator()
    
    for combo in combos:
        sequence_str = ' '.join(combo.sequence)
        print(f"{combo.id:<4} {combo.name:<25} {sequence_str:<40} {combo.length:<6}")


def demo_basic_combos():
    """Demonstrate basic combo detection."""
    print_header("BASIC COMBO DEMONSTRATIONS")
    
    fsm = ComboStateMachine(timeout=1.0)
    
    # Demo 1: Hadoken
    print("\n🎮 Demo 1: Hadoken (→ → → Space)")
    print_separator()
    fsm.reset()
    
    inputs = ['→', '→', '→', 'Space']
    current_time = time.time()
    
    for i, direction in enumerate(inputs):
        result = fsm.process_input(direction, current_time + i * 0.2)
        print(f"Input {i+1}: {direction}")
        print(f"Result: {result}\n")
    
    # Demo 2: Shoryuken
    print("\n🎮 Demo 2: Shoryuken (↑ ↓ ↑ → Space)")
    print_separator()
    fsm.reset()
    
    inputs = ['↑', '↓', '↑', '→', 'Space']
    current_time = time.time()
    
    for i, direction in enumerate(inputs):
        result = fsm.process_input(direction, current_time + i * 0.15)
        print(f"Input {i+1}: {direction}")
        print(f"Result: {result}\n")


def demo_timeout_reset():
    """Demonstrate timeout reset behavior."""
    print_header("TIMEOUT RESET DEMONSTRATION")
    
    fsm = ComboStateMachine(timeout=1.0)
    fsm.reset()
    
    print("\nAttempting Hadoken with timeout...")
    print_separator()
    
    current_time = time.time()
    
    # First two inputs
    print("Input 1: → (t=0.0s)")
    result = fsm.process_input('→', current_time)
    print(f"Result: {result}\n")
    
    print("Input 2: → (t=0.3s, Δt=0.3s)")
    result = fsm.process_input('→', current_time + 0.3)
    print(f"Result: {result}\n")
    
    # Wait too long (>1s)
    print("Input 3: → (t=1.5s, Δt=1.2s) ⚠️ TIMEOUT!")
    result = fsm.process_input('→', current_time + 1.5)
    print(f"Result: {result}\n")
    
    print("Input 4: Space")
    result = fsm.process_input('Space', current_time + 1.7)
    print(f"Result: {result}")


def demo_special_hold():
    """Demonstrate special Space hold detection."""
    print_header("SPECIAL SPACE HOLD DEMONSTRATION")
    
    fsm = ComboStateMachine(timeout=1.0)
    fsm.reset()
    
    print("\nExecuting Hadoken with Space hold...")
    print_separator()
    
    current_time = time.time()
    
    # Execute Hadoken
    inputs = ['→', '→', '→', 'Space']
    for i, direction in enumerate(inputs):
        result = fsm.process_input(direction, current_time + i * 0.2)
        print(f"Input: {direction}")
        print(f"Result: {result}\n")
    
    # Check special hold after 2.5 seconds
    print("Holding Space for 2.5 seconds...")
    time.sleep(0.5)  # Simulate some delay
    
    special_result = fsm.check_special_hold(current_time + 0.8 + 2.5)
    if special_result:
        print(f"Result: {special_result}")
    else:
        print("Special hold not activated (need 2-3 second hold)")


def demo_advanced_combos():
    """Demonstrate advanced combo detection."""
    print_header("ADVANCED COMBO DEMONSTRATIONS")
    
    fsm = ComboStateMachine(timeout=1.0)
    
    # Demo 1: Giga Hadoken
    print("\n🔥 Demo 1: Giga Hadoken (→ → → ↓ ↑ → Space)")
    print_separator()
    fsm.reset()
    
    inputs = ['→', '→', '→', '↓', '↑', '→', 'Space']
    current_time = time.time()
    
    for i, direction in enumerate(inputs):
        result = fsm.process_input(direction, current_time + i * 0.15)
        print(f"Input {i+1}: {direction} | {result[:50]}...")
    
    # Demo 2: Ultimate Hurricane Kick
    print("\n\n💨 Demo 2: Ultimate Hurricane Kick (→ → ↑ ↓ → ↑ → → Space)")
    print_separator()
    fsm.reset()
    
    inputs = ['→', '→', '↑', '↓', '→', '↑', '→', '→', 'Space']
    current_time = time.time()
    
    for i, direction in enumerate(inputs):
        result = fsm.process_input(direction, current_time + i * 0.12)
        if "COMBO DETECTED" in result:
            print(f"Input {i+1}: {direction}")
            print(result)
        else:
            print(f"Input {i+1}: {direction}")


def demo_invalid_sequence():
    """Demonstrate invalid sequence handling."""
    print_header("INVALID SEQUENCE HANDLING")
    
    fsm = ComboStateMachine(timeout=1.0)
    fsm.reset()
    
    print("\nAttempting invalid combo (wrong inputs)...")
    print_separator()
    
    current_time = time.time()
    
    inputs = ['→', '→', '↑', '←', 'Space']  # Not a valid combo
    
    for i, direction in enumerate(inputs):
        result = fsm.process_input(direction, current_time + i * 0.2)
        print(f"Input {i+1}: {direction}")
        print(f"Result: {result}\n")


def interactive_mode():
    """Run interactive mode for combo detection."""
    print_header("INTERACTIVE COMBO DETECTOR")
    
    print("\n🎮 Interactive Combo Detection Mode")
    print_separator()
    print("\nControls:")
    print("  right/r/→ : Right arrow")
    print("  left/l/←  : Left arrow")
    print("  up/u/↑    : Up arrow")
    print("  down/d/↓  : Down arrow")
    print("  space/s   : Space button")
    print("\nCommands:")
    print("  reset     : Reset FSM to initial state")
    print("  combos    : Show all available combos")
    print("  quit/q    : Exit interactive mode")
    print_separator()
    
    fsm = ComboStateMachine(timeout=1.0)
    fsm.reset()
    
    print("\n💡 Tip: Enter inputs one at a time. Combos must be completed within 1 second!")
    
    while True:
        print("\n" + "-" * 70)
        try:
            user_input = input("\n➤ Input: ").strip()
            
            # Handle empty input
            if not user_input:
                continue
            
            # Handle quit command
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Thanks for playing! Goodbye!")
                break
            
            # Handle reset command
            if user_input.lower() == 'reset':
                fsm.reset()
                print("✓ FSM reset to IDLE state")
                print("  Current State: IDLE")
                print("  Buffer: []")
                continue
            
            # Handle combos command
            if user_input.lower() == 'combos':
                display_all_combos()
                continue
            
            # Parse input to internal format
            direction = parse_input(user_input)
            
            if direction is None:
                print(f"❌ Unknown input: '{user_input}'")
                print("   Valid inputs: right/r, left/l, up/u, down/d, space/s")
                continue
            
            # Process input
            current_time = time.time()
            result = fsm.process_input(direction, current_time)
            
            # Display result with formatting
            print(f"\n✓ Processed: {direction}")
            print(result)
            
            # Display current FSM state
            print(f"\n📊 Current State: {fsm.current_state.name}")
            print(f"   Buffer: {format_buffer_display(fsm.input_buffer.get_sequence())}")
            
            # Show potential combos if in tracking state
            if fsm.current_state.name == 'TRACKING' and fsm.input_buffer.get_sequence():
                sequence = fsm.input_buffer.get_sequence()
                factory = ComboFactory()
                potential = [c for c in factory.get_all_combos() if c.is_partial_match(sequence)]
                if potential:
                    print(f"\n🎯 Potential Combos ({len(potential)}):")
                    for combo in potential[:3]:  # Show top 3
                        remaining = combo.sequence[len(sequence):]
                        print(f"   • {combo.name}: next → {', '.join(remaining)}")
            
            # Show special hold tip if combo just detected
            if "COMBO DETECTED" in result and "Space" in fsm.input_buffer.get_sequence():
                print("\n💡 Tip: Hold Space for 2-3 seconds to activate special move!")
                
        except KeyboardInterrupt:
            print("\n\n👋 Interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()


def main():
    """Main demonstration program."""
    print("\n" + "═" * 70)
    print("  🎮 FINITE STATE MACHINE (FSM) DEMONSTRATION")
    print("  Fighting Game Combo Detector with Timing Logic")
    print("═" * 70)
    
    # Display all available combos
    display_all_combos()
    
    # Run demonstrations
    demo_basic_combos()
    demo_timeout_reset()
    demo_special_hold()
    demo_advanced_combos()
    demo_invalid_sequence()
    
    # Ask if user wants interactive mode
    print("\n" + "=" * 70)
    response = input("\n🎮 Try interactive combo detector? (y/n): ").strip().lower()
    if response in ['y', 'yes']:
        interactive_mode()
    
    print("\n" + "═" * 70)
    print("  Thank you for using the FSM demonstration!")
    print("═" * 70 + "\n")


if __name__ == "__main__":
    main()
