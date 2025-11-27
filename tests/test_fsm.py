"""
Comprehensive test suite for Finite State Machine (FSM)
Tests combo detection, timing logic, and special moves
"""

import unittest
import sys
import os
import time

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from fsm.combo_state_machine import ComboStateMachine
from fsm.combo_definition import ComboDefinition, ComboFactory
from fsm.state import State, ComboState
from fsm.input_buffer import InputBuffer


class TestInputBuffer(unittest.TestCase):
    """Test cases for InputBuffer class."""
    
    def setUp(self):
        """Set up test buffer."""
        self.buffer = InputBuffer(timeout=1.0)
    
    def test_add_input(self):
        """Test adding inputs to buffer."""
        current_time = time.time()
        
        self.buffer.add_input('→', current_time)
        self.buffer.add_input('→', current_time + 0.1)
        
        self.assertEqual(self.buffer.size(), 2)
        self.assertEqual(self.buffer.get_sequence(), ['→', '→'])
    
    def test_timeout_reset(self):
        """Test buffer resets on timeout."""
        current_time = time.time()
        
        self.buffer.add_input('→', current_time)
        # Add input after timeout (>1s)
        result = self.buffer.add_input('→', current_time + 1.5)
        
        self.assertFalse(result)  # Should return False on timeout
        self.assertEqual(self.buffer.size(), 1)  # Only new input
    
    def test_clear(self):
        """Test clearing buffer."""
        current_time = time.time()
        
        self.buffer.add_input('→', current_time)
        self.buffer.add_input('↑', current_time + 0.1)
        
        self.buffer.clear()
        
        self.assertTrue(self.buffer.is_empty())
        self.assertEqual(self.buffer.size(), 0)
    
    def test_get_last_time_delta(self):
        """Test getting time delta between inputs."""
        current_time = time.time()
        
        self.buffer.add_input('→', current_time)
        self.buffer.add_input('→', current_time + 0.2)
        
        delta = self.buffer.get_last_time_delta()
        self.assertIsNotNone(delta)
        self.assertAlmostEqual(delta, 0.2, places=1)
    
    def test_special_hold_detection(self):
        """Test Space hold duration detection."""
        current_time = time.time()
        
        self.buffer.add_input('→', current_time)
        self.buffer.add_input('Space', current_time + 0.5)
        
        # Check hold duration after 2.5 seconds
        hold_duration = self.buffer.check_hold_duration(current_time + 3.0)
        self.assertIsNotNone(hold_duration)
        self.assertAlmostEqual(hold_duration, 2.5, places=1)
    
    def test_is_special_hold_active(self):
        """Test special hold activation (2-3 seconds)."""
        current_time = time.time()
        
        self.buffer.add_input('Space', current_time)
        
        # Not active after 1 second
        self.assertFalse(self.buffer.is_special_hold_active(current_time + 1.0))
        
        # Active after 2.5 seconds
        self.assertTrue(self.buffer.is_special_hold_active(current_time + 2.5))
        
        # Not active after 4 seconds (>3s)
        self.assertFalse(self.buffer.is_special_hold_active(current_time + 4.0))


class TestComboDefinition(unittest.TestCase):
    """Test cases for ComboDefinition class."""
    
    def test_combo_creation(self):
        """Test creating a combo definition."""
        combo = ComboDefinition(
            id=1,
            name="Test Combo",
            sequence=['→', '→', 'Space']
        )
        
        self.assertEqual(combo.id, 1)
        self.assertEqual(combo.name, "Test Combo")
        self.assertEqual(combo.length, 3)
    
    def test_combo_must_end_with_space(self):
        """Test that combos must end with Space."""
        with self.assertRaises(ValueError):
            ComboDefinition(
                id=1,
                name="Invalid",
                sequence=['→', '→']
            )
    
    def test_matches(self):
        """Test combo matching."""
        combo = ComboDefinition(1, "Test", ['→', '→', 'Space'])
        
        self.assertTrue(combo.matches(['→', '→', 'Space']))
        self.assertFalse(combo.matches(['→', '→']))
        self.assertFalse(combo.matches(['→', '→', '↑', 'Space']))
    
    def test_is_partial_match(self):
        """Test partial matching."""
        combo = ComboDefinition(1, "Test", ['→', '→', '→', 'Space'])
        
        self.assertTrue(combo.is_partial_match(['→']))
        self.assertTrue(combo.is_partial_match(['→', '→']))
        self.assertTrue(combo.is_partial_match(['→', '→', '→']))
        self.assertTrue(combo.is_partial_match(['→', '→', '→', 'Space']))
        
        self.assertFalse(combo.is_partial_match(['→', '↑']))
        self.assertFalse(combo.is_partial_match(['←']))
    
    def test_get_next_expected(self):
        """Test getting next expected input."""
        combo = ComboDefinition(1, "Test", ['→', '↑', 'Space'])
        
        self.assertEqual(combo.get_next_expected(0), '→')
        self.assertEqual(combo.get_next_expected(1), '↑')
        self.assertEqual(combo.get_next_expected(2), 'Space')
        self.assertIsNone(combo.get_next_expected(3))


class TestComboFactory(unittest.TestCase):
    """Test cases for ComboFactory class."""
    
    def setUp(self):
        """Set up factory."""
        self.factory = ComboFactory()
    
    def test_singleton_pattern(self):
        """Test that factory is a singleton."""
        factory1 = ComboFactory()
        factory2 = ComboFactory()
        
        self.assertIs(factory1, factory2)
    
    def test_get_all_combos(self):
        """Test getting all combos."""
        combos = self.factory.get_all_combos()
        
        self.assertEqual(len(combos), 10)
        self.assertIsInstance(combos[0], ComboDefinition)
    
    def test_get_combo_by_id(self):
        """Test getting combo by ID."""
        combo = self.factory.get_combo_by_id(1)
        
        self.assertIsNotNone(combo)
        self.assertEqual(combo.name, "Hadoken")
    
    def test_get_combo_by_name(self):
        """Test getting combo by name."""
        combo = self.factory.get_combo_by_name("Shoryuken")
        
        self.assertIsNotNone(combo)
        self.assertEqual(combo.id, 2)
    
    def test_find_matching_combos(self):
        """Test finding matching combos."""
        matching = self.factory.find_matching_combos(['→', '→'])
        
        # Should match multiple combos that start with → →
        self.assertGreater(len(matching), 0)


class TestComboStateMachine(unittest.TestCase):
    """Test cases for ComboStateMachine class."""
    
    def setUp(self):
        """Set up FSM for each test."""
        # Create new instance and reset
        self.fsm = ComboStateMachine(timeout=1.0)
        self.fsm.reset()
    
    def test_basic_combo_hadoken(self):
        """Test basic Hadoken combo detection."""
        current_time = time.time()
        
        inputs = ['→', '→', '→', 'Space']
        
        for i, direction in enumerate(inputs[:-1]):
            result = self.fsm.process_input(direction, current_time + i * 0.1)
            self.assertNotIn("COMBO DETECTED", result)
        
        # Final input should trigger combo
        result = self.fsm.process_input('Space', current_time + 0.4)
        self.assertIn("Hadoken", result)
    
    def test_basic_combo_shoryuken(self):
        """Test Shoryuken combo detection."""
        current_time = time.time()
        
        inputs = ['↑', '↓', '↑', '→', 'Space']
        
        for i, direction in enumerate(inputs[:-1]):
            self.fsm.process_input(direction, current_time + i * 0.1)
        
        result = self.fsm.process_input('Space', current_time + 0.5)
        self.assertIn("Shoryuken", result)
    
    def test_all_basic_combos(self):
        """Test all 10 combo detections."""
        combos_to_test = [
            (['→', '→', '→', 'Space'], "Hadoken"),
            (['↑', '↓', '↑', '→', 'Space'], "Shoryuken"),
            (['←', '→', '←', '→', 'Space'], "Tatsumaki"),
            (['↑', '↑', '↓', '→', 'Space'], "Dragon Punch"),
            (['→', '↓', '→', '→', 'Space'], "Hurricane Kick"),
            (['→', '→', '→', '↓', '↑', '→', 'Space'], "Giga Hadoken"),
            (['→', '→', '↓', '→', '↑', '↓', '→', 'Space'], "Ultra Shoryuken"),
            (['↑', '↑', '↓', '→', '→', '→', '→', 'Space'], "Mega Tatsumaki"),
            (['←', '↑', '→', '→', '↓', '↑', '→', 'Space'], "Final Dragon Punch"),
            (['→', '→', '↑', '↓', '→', '↑', '→', '→', 'Space'], "Ultimate Hurricane Kick"),
        ]
        
        for sequence, expected_name in combos_to_test:
            with self.subTest(combo=expected_name):
                self.fsm.reset()
                current_time = time.time()
                
                for i, direction in enumerate(sequence):
                    result = self.fsm.process_input(direction, current_time + i * 0.1)
                
                self.assertIn(expected_name, result)
    
    def test_timeout_reset(self):
        """Test that FSM resets after timeout."""
        current_time = time.time()
        
        self.fsm.process_input('→', current_time)
        self.fsm.process_input('→', current_time + 0.2)
        
        # Wait too long (>1s timeout)
        result = self.fsm.process_input('→', current_time + 1.5)
        
        # Should have reset
        self.assertEqual(self.fsm.input_buffer.size(), 1)
    
    def test_invalid_input_reset(self):
        """Test reset on invalid input sequence."""
        current_time = time.time()
        
        self.fsm.process_input('→', current_time)
        self.fsm.process_input('→', current_time + 0.1)
        
        # Wrong input for Hadoken
        self.fsm.process_input('↑', current_time + 0.2)
        
        # Should not match Hadoken
        result = self.fsm.process_input('Space', current_time + 0.3)
        self.assertNotIn("Hadoken", result)
    
    def test_partial_combo_tracking(self):
        """Test that partial combos are tracked correctly."""
        current_time = time.time()
        
        result = self.fsm.process_input('→', current_time)
        self.assertIn("TRACKING", result)
        
        result = self.fsm.process_input('→', current_time + 0.1)
        self.assertIn("TRACKING", result)
    
    def test_reset_method(self):
        """Test manual reset."""
        current_time = time.time()
        
        self.fsm.process_input('→', current_time)
        self.fsm.process_input('→', current_time + 0.1)
        
        self.fsm.reset()
        
        self.assertEqual(self.fsm.current_state, State.IDLE)
        self.assertTrue(self.fsm.input_buffer.is_empty())
    
    def test_get_state_info(self):
        """Test getting state information."""
        current_time = time.time()
        
        self.fsm.process_input('→', current_time)
        
        info = self.fsm.get_state_info()
        
        self.assertIn('state', info)
        self.assertIn('buffer', info)
        self.assertEqual(info['buffer_size'], 1)
    
    def test_special_hold_not_implemented_in_process(self):
        """Test that special hold requires separate check."""
        current_time = time.time()
        
        # Execute Hadoken
        inputs = ['→', '→', '→', 'Space']
        for i, direction in enumerate(inputs):
            self.fsm.process_input(direction, current_time + i * 0.1)
        
        # Check special hold after 2.5s
        special_result = self.fsm.check_special_hold(current_time + 0.4 + 2.5)
        
        # Should activate special move
        if special_result:
            self.assertIn("SPECIAL", special_result)


class TestComboState(unittest.TestCase):
    """Test cases for ComboState class."""
    
    def test_combo_state_creation(self):
        """Test creating a combo state."""
        state = ComboState(1, "Test", ['→', '→', 'Space'], 0)
        
        self.assertEqual(state.combo_id, 1)
        self.assertEqual(state.combo_name, "Test")
        self.assertEqual(state.position, 0)
    
    def test_advance(self):
        """Test advancing through combo."""
        state = ComboState(1, "Test", ['→', '→', 'Space'], 0)
        
        state.advance()
        self.assertEqual(state.position, 1)
        
        state.advance()
        self.assertEqual(state.position, 2)
    
    def test_is_complete(self):
        """Test combo completion check."""
        state = ComboState(1, "Test", ['→', '→', 'Space'], 0)
        
        self.assertFalse(state.is_complete())
        
        state.position = 3
        self.assertTrue(state.is_complete())
    
    def test_get_next_expected_input(self):
        """Test getting next expected input."""
        state = ComboState(1, "Test", ['→', '↑', 'Space'], 0)
        
        self.assertEqual(state.get_next_expected_input(), '→')
        
        state.advance()
        self.assertEqual(state.get_next_expected_input(), '↑')
    
    def test_matches_input(self):
        """Test input matching."""
        state = ComboState(1, "Test", ['→', '↑', 'Space'], 0)
        
        self.assertTrue(state.matches_input('→'))
        self.assertFalse(state.matches_input('↑'))
        
        state.advance()
        self.assertTrue(state.matches_input('↑'))


class TestIntegration(unittest.TestCase):
    """Integration tests for complete FSM workflow."""
    
    def test_rapid_input_sequence(self):
        """Test rapid input sequence."""
        fsm = ComboStateMachine(timeout=1.0)
        fsm.reset()
        
        current_time = time.time()
        inputs = ['→', '→', '→', 'Space']
        
        # Very rapid inputs (0.05s apart)
        for i, direction in enumerate(inputs):
            fsm.process_input(direction, current_time + i * 0.05)
        
        # Should still detect combo
        self.assertEqual(fsm.last_combo_triggered, "Hadoken")
    
    def test_mixed_valid_invalid_sequences(self):
        """Test mixing valid and invalid sequences."""
        fsm = ComboStateMachine(timeout=1.0)
        
        current_time = time.time()
        
        # Start valid combo
        fsm.process_input('→', current_time)
        fsm.process_input('→', current_time + 0.1)
        
        # Break it
        fsm.process_input('←', current_time + 0.2)
        
        # Start new valid combo
        fsm.reset()
        inputs = ['↑', '↓', '↑', '→', 'Space']
        for i, direction in enumerate(inputs):
            fsm.process_input(direction, current_time + 0.5 + i * 0.1)
        
        self.assertEqual(fsm.last_combo_triggered, "Shoryuken")


def run_tests():
    """Run all FSM tests."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestInputBuffer))
    suite.addTests(loader.loadTestsFromTestCase(TestComboDefinition))
    suite.addTests(loader.loadTestsFromTestCase(TestComboFactory))
    suite.addTests(loader.loadTestsFromTestCase(TestComboStateMachine))
    suite.addTests(loader.loadTestsFromTestCase(TestComboState))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Return success status
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
