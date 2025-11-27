"""
Comprehensive test suite for Pushdown Automata (PDA)
Tests expression validation and notation conversions
"""

import unittest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pda.expression_pda import ExpressionPDA
from pda.infix_parser import InfixParser
from pda.postfix_parser import PostfixParser
from pda.prefix_parser import PrefixParser
from pda.stack_utils import Stack


class TestStack(unittest.TestCase):
    """Test cases for Stack utility class."""
    
    def setUp(self):
        """Set up test stack."""
        self.stack = Stack()
    
    def test_push_and_pop(self):
        """Test basic push and pop operations."""
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(3)
        
        self.assertEqual(self.stack.pop(), 3)
        self.assertEqual(self.stack.pop(), 2)
        self.assertEqual(self.stack.pop(), 1)
    
    def test_peek(self):
        """Test peek operation."""
        self.stack.push('a')
        self.stack.push('b')
        
        self.assertEqual(self.stack.peek(), 'b')
        self.assertEqual(self.stack.peek(), 'b')  # Should not remove
        self.assertEqual(self.stack.size(), 2)
    
    def test_is_empty(self):
        """Test empty check."""
        self.assertTrue(self.stack.is_empty())
        self.stack.push(1)
        self.assertFalse(self.stack.is_empty())
        self.stack.pop()
        self.assertTrue(self.stack.is_empty())
    
    def test_size(self):
        """Test size method."""
        self.assertEqual(self.stack.size(), 0)
        self.stack.push(1)
        self.assertEqual(self.stack.size(), 1)
        self.stack.push(2)
        self.assertEqual(self.stack.size(), 2)
        self.stack.pop()
        self.assertEqual(self.stack.size(), 1)


class TestExpressionPDA(unittest.TestCase):
    """Test cases for PDA expression validation."""
    
    def setUp(self):
        """Set up test PDA."""
        self.pda = ExpressionPDA()
    
    def test_validate_infix_valid(self):
        """Test valid infix expressions."""
        valid_expressions = [
            "3+4",
            "3+4*2",
            "(3+4)*2",
            "a+b*c-d/e",
            "((a+b)*c-d)/e",
            "1+2+3+4",
            "123+456",
        ]
        
        for expr in valid_expressions:
            with self.subTest(expr=expr):
                self.assertTrue(self.pda.validate_infix(expr),
                              f"Expected {expr} to be valid")
    
    def test_validate_infix_invalid(self):
        """Test invalid infix expressions."""
        invalid_expressions = [
            "",
            "3++4",
            "3+*4",
            "+3+4",
            "3+4+",
            "(3+4",
            "3+4)",
            "((3+4)",
            "3 4",
            "a b",
        ]
        
        for expr in invalid_expressions:
            with self.subTest(expr=expr):
                self.assertFalse(self.pda.validate_infix(expr),
                               f"Expected {expr} to be invalid")
    
    def test_validate_postfix_valid(self):
        """Test valid postfix expressions."""
        valid_expressions = [
            "3 4 +",
            "3 4 2 * +",
            "3 4 + 2 *",
            "a b + c * d e / -",
            "1 2 + 3 4 + *",
        ]
        
        for expr in valid_expressions:
            with self.subTest(expr=expr):
                self.assertTrue(self.pda.validate_postfix(expr),
                              f"Expected {expr} to be valid")
    
    def test_validate_postfix_invalid(self):
        """Test invalid postfix expressions."""
        invalid_expressions = [
            "",
            "3 4",
            "3 4 + +",
            "+ 3 4",
            "3 + 4",
            "3 4 5 + ",
        ]
        
        for expr in invalid_expressions:
            with self.subTest(expr=expr):
                self.assertFalse(self.pda.validate_postfix(expr),
                               f"Expected {expr} to be invalid")
    
    def test_validate_prefix_valid(self):
        """Test valid prefix expressions."""
        valid_expressions = [
            "+ 3 4",
            "+ 3 * 4 2",
            "* + 3 4 2",
            "- * + a b c / d e",
            "* + 1 2 + 3 4",
        ]
        
        for expr in valid_expressions:
            with self.subTest(expr=expr):
                self.assertTrue(self.pda.validate_prefix(expr),
                              f"Expected {expr} to be valid")
    
    def test_validate_prefix_invalid(self):
        """Test invalid prefix expressions."""
        invalid_expressions = [
            "",
            "3 4",
            "+ + 3 4",
            "3 4 +",
            "+ 3",
            "+ 3 4 5",
        ]
        
        for expr in invalid_expressions:
            with self.subTest(expr=expr):
                self.assertFalse(self.pda.validate_prefix(expr),
                               f"Expected {expr} to be invalid")


class TestInfixParser(unittest.TestCase):
    """Test cases for infix notation conversions."""
    
    def setUp(self):
        """Set up test parser."""
        self.parser = InfixParser()
        self.postfix_parser = PostfixParser()
        self.prefix_parser = PrefixParser()
    
    def test_infix_to_postfix(self):
        """Test infix to postfix conversion."""
        test_cases = [
            ("3+4", "3 4 +"),
            ("3+4*2", "3 4 2 * +"),
            ("(3+4)*2", "3 4 + 2 *"),
            ("a+b*c", "a b c * +"),
            ("a+b*c-d/e", "a b c * + d e / -"),
        ]
        
        for infix, expected_postfix in test_cases:
            with self.subTest(infix=infix):
                result = self.parser.to_postfix(infix)
                self.assertEqual(result, expected_postfix)
    
    def test_infix_to_prefix(self):
        """Test infix to prefix conversion."""
        test_cases = [
            ("3+4", "+ 3 4"),
            ("3+4*2", "+ 3 * 4 2"),
            ("(3+4)*2", "* + 3 4 2"),
            ("a+b*c", "+ a * b c"),
        ]
        
        for infix, expected_prefix in test_cases:
            with self.subTest(infix=infix):
                result = self.parser.to_prefix(infix)
                self.assertEqual(result, expected_prefix)
    
    def test_infix_conversion_roundtrip(self):
        """Test roundtrip conversion: infix → postfix → infix."""
        test_expressions = [
            "3+4*2",
            "(3+4)*2",
            "a+b*c",
        ]
        
        for original in test_expressions:
            with self.subTest(original=original):
                # Infix → Postfix → Infix
                postfix = self.parser.to_postfix(original)
                back_to_infix = self.postfix_parser.to_infix(postfix)
                
                # Result should be equivalent (may have extra parentheses)
                self.assertIsNotNone(back_to_infix)


class TestPostfixParser(unittest.TestCase):
    """Test cases for postfix notation conversions."""
    
    def setUp(self):
        """Set up test parser."""
        self.parser = PostfixParser()
    
    def test_postfix_to_infix(self):
        """Test postfix to infix conversion."""
        test_cases = [
            ("3 4 +", "(3+4)"),
            ("3 4 2 * +", "(3+(4*2))"),
            ("3 4 + 2 *", "((3+4)*2)"),
            ("a b c * +", "(a+(b*c))"),
        ]
        
        for postfix, expected_infix in test_cases:
            with self.subTest(postfix=postfix):
                result = self.parser.to_infix(postfix)
                self.assertEqual(result, expected_infix)
    
    def test_postfix_to_prefix(self):
        """Test postfix to prefix conversion."""
        test_cases = [
            ("3 4 +", "+ 3 4"),
            ("3 4 2 * +", "+ 3 * 4 2"),
            ("3 4 + 2 *", "* + 3 4 2"),
        ]
        
        for postfix, expected_prefix in test_cases:
            with self.subTest(postfix=postfix):
                result = self.parser.to_prefix(postfix)
                self.assertEqual(result, expected_prefix)


class TestPrefixParser(unittest.TestCase):
    """Test cases for prefix notation conversions."""
    
    def setUp(self):
        """Set up test parser."""
        self.parser = PrefixParser()
    
    def test_prefix_to_infix(self):
        """Test prefix to infix conversion."""
        test_cases = [
            ("+ 3 4", "(3+4)"),
            ("+ 3 * 4 2", "(3+(4*2))"),
            ("* + 3 4 2", "((3+4)*2)"),
            ("+ a * b c", "(a+(b*c))"),
        ]
        
        for prefix, expected_infix in test_cases:
            with self.subTest(prefix=prefix):
                result = self.parser.to_infix(prefix)
                self.assertEqual(result, expected_infix)
    
    def test_prefix_to_postfix(self):
        """Test prefix to postfix conversion."""
        test_cases = [
            ("+ 3 4", "3 4 +"),
            ("+ 3 * 4 2", "3 4 2 * +"),
            ("* + 3 4 2", "3 4 + 2 *"),
        ]
        
        for prefix, expected_postfix in test_cases:
            with self.subTest(prefix=prefix):
                result = self.parser.to_postfix(prefix)
                self.assertEqual(result, expected_postfix)


class TestCompleteConversions(unittest.TestCase):
    """Test complete conversion cycles between all notations."""
    
    def setUp(self):
        """Set up all parsers."""
        self.infix_parser = InfixParser()
        self.postfix_parser = PostfixParser()
        self.prefix_parser = PrefixParser()
    
    def test_full_cycle_from_infix(self):
        """Test: infix → postfix → infix → prefix → infix."""
        original_infix = "3+4*2"
        
        # Infix → Postfix
        postfix = self.infix_parser.to_postfix(original_infix)
        self.assertEqual(postfix, "3 4 2 * +")
        
        # Postfix → Infix
        infix1 = self.postfix_parser.to_infix(postfix)
        self.assertEqual(infix1, "(3+(4*2))")
        
        # Infix → Prefix
        prefix = self.infix_parser.to_prefix(original_infix)
        self.assertEqual(prefix, "+ 3 * 4 2")
        
        # Prefix → Infix
        infix2 = self.prefix_parser.to_infix(prefix)
        self.assertEqual(infix2, "(3+(4*2))")
    
    def test_cross_conversions(self):
        """Test cross-conversions between all formats."""
        # Start with postfix
        postfix = "3 4 2 * +"
        
        # Postfix → Prefix
        prefix = self.postfix_parser.to_prefix(postfix)
        self.assertEqual(prefix, "+ 3 * 4 2")
        
        # Prefix → Postfix (should match original)
        back_to_postfix = self.prefix_parser.to_postfix(prefix)
        self.assertEqual(back_to_postfix, postfix)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error handling."""
    
    def setUp(self):
        """Set up parsers."""
        self.infix_parser = InfixParser()
        self.postfix_parser = PostfixParser()
        self.prefix_parser = PrefixParser()
    
    def test_single_operand(self):
        """Test expressions with single operand."""
        pda = ExpressionPDA()
        self.assertTrue(pda.validate_infix("3"))
        self.assertTrue(pda.validate_infix("a"))
    
    def test_complex_nested_expression(self):
        """Test complex nested expressions."""
        complex_infix = "((a+b)*c-d)/e"
        result = self.infix_parser.to_postfix(complex_infix)
        self.assertIsNotNone(result)
    
    def test_invalid_expression_raises_error(self):
        """Test that invalid expressions raise ValueError."""
        with self.assertRaises(ValueError):
            self.infix_parser.to_postfix("3++4")
        
        with self.assertRaises(ValueError):
            self.postfix_parser.to_infix("3 4 + +")
        
        with self.assertRaises(ValueError):
            self.prefix_parser.to_infix("+ + 3 4")


def run_tests():
    """Run all PDA tests."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestStack))
    suite.addTests(loader.loadTestsFromTestCase(TestExpressionPDA))
    suite.addTests(loader.loadTestsFromTestCase(TestInfixParser))
    suite.addTests(loader.loadTestsFromTestCase(TestPostfixParser))
    suite.addTests(loader.loadTestsFromTestCase(TestPrefixParser))
    suite.addTests(loader.loadTestsFromTestCase(TestCompleteConversions))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Return success status
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
