"""
Pushdown Automata for Expression Validation
Validates mathematical expressions in infix, prefix, and postfix notation
"""

from typing import Set
from .stack_utils import Stack


class ExpressionPDA:
    """
    Pushdown Automata implementation for validating mathematical expressions.
    
    States:
        - q0: Initial state
        - q1: Reading operands/operators
        - q2: Processing operators
        - q3: Final accepting state
        - error: Error state
    
    Stack symbols:
        - Z0: Initial stack symbol
        - Operands: 0-9
        - Operators: +, -, *, /
        - Parentheses: (, )
    """
    
    # Define operators and their precedence
    OPERATORS: Set[str] = {'+', '-', '*', '/'}
    PRECEDENCE = {'+': 1, '-': 1, '*': 2, '/': 2}
    
    def __init__(self):
        """Initialize the PDA with initial state and stack."""
        self.stack = Stack()
        self.current_state = 'q0'
    
    def is_operator(self, char: str) -> bool:
        """
        Check if a character is an operator.
        
        Args:
            char: Character to check
            
        Returns:
            True if char is an operator, False otherwise
        """
        return char in self.OPERATORS
    
    def is_operand(self, char: str) -> bool:
        """
        Check if a character is an operand (digit).
        
        Args:
            char: Character to check
            
        Returns:
            True if char is a digit, False otherwise
        """
        return char.isdigit() or char.isalpha()
    
    def get_precedence(self, operator: str) -> int:
        """
        Get the precedence value of an operator.
        
        Args:
            operator: The operator to check
            
        Returns:
            Precedence value (higher = higher precedence)
        """
        return self.PRECEDENCE.get(operator, 0)
    
    def validate_infix(self, expression: str) -> bool:
        """
        Validate an infix expression using PDA.
        
        Algorithm:
        1. Check balanced parentheses using stack
        2. Verify operand-operator pattern
        3. Ensure no consecutive operators
        
        Args:
            expression: Infix expression to validate
            
        Returns:
            True if valid, False otherwise
        """
        if not expression or expression.strip() == "":
            return False
        
        # Tokenize while preserving intended separation (spaces separate tokens)
        tokens = []
        number_buf = ""
        for ch in expression:
            if ch.isspace():
                # flush any current number when a space is encountered
                if number_buf:
                    tokens.append(number_buf)
                    number_buf = ""
                continue
            if ch.isdigit():
                number_buf += ch
                continue
            # flush number before handling non-digit token
            if number_buf:
                tokens.append(number_buf)
                number_buf = ""
            if ch in self.OPERATORS or ch in '()' or ch.isalpha():
                tokens.append(ch)
            else:
                return False

        if number_buf:
            tokens.append(number_buf)

        if not tokens:
            return False

        # Reset state
        self.stack.clear()
        operand_expected = True

        for tok in tokens:
            if tok == '(':
                self.stack.push(tok)
                operand_expected = True
            elif tok == ')':
                if self.stack.is_empty() or self.stack.peek() != '(':
                    return False
                self.stack.pop()
                # after closing paren, an operator may follow
                operand_expected = False
            elif tok in self.OPERATORS:
                if operand_expected:
                    return False
                operand_expected = True
            else:
                # operand: either a multi-digit number or single letter variable
                if tok.isdigit():
                    if not operand_expected:
                        return False
                    operand_expected = False
                elif len(tok) == 1 and tok.isalpha():
                    if not operand_expected:
                        return False
                    operand_expected = False
                else:
                    # disallow multi-letter identifiers in this grammar
                    return False

        # valid if all parens closed and expression doesn't end expecting operand
        return self.stack.is_empty() and not operand_expected
    
    def validate_postfix(self, expression: str) -> bool:
        """
        Validate a postfix expression using PDA.
        
        Algorithm:
        1. Push operands onto stack
        2. Pop two operands for each operator
        3. Final stack should have exactly one element
        
        Args:
            expression: Postfix expression to validate
            
        Returns:
            True if valid, False otherwise
        """
        if not expression or expression.strip() == "":
            return False
        
        tokens = expression.split()
        if not tokens:
            return False
        
        self.stack.clear()
        
        for token in tokens:
            if self.is_operand(token):
                self.stack.push(token)
            elif self.is_operator(token):
                # Need at least 2 operands for binary operator
                if self.stack.size() < 2:
                    return False
                self.stack.pop()
                self.stack.pop()
                self.stack.push('result')  # Push dummy result
            else:
                # Invalid token
                return False
        
        # Should have exactly one element in stack
        return self.stack.size() == 1
    
    def validate_prefix(self, expression: str) -> bool:
        """
        Validate a prefix expression using PDA.
        
        Algorithm:
        1. Process expression from right to left
        2. Push operands onto stack
        3. Pop two operands for each operator
        4. Final stack should have exactly one element
        
        Args:
            expression: Prefix expression to validate
            
        Returns:
            True if valid, False otherwise
        """
        if not expression or expression.strip() == "":
            return False
        
        tokens = expression.split()
        if not tokens:
            return False
        
        self.stack.clear()
        
        # Process from right to left for prefix
        for token in reversed(tokens):
            if self.is_operand(token):
                self.stack.push(token)
            elif self.is_operator(token):
                # Need at least 2 operands for binary operator
                if self.stack.size() < 2:
                    return False
                self.stack.pop()
                self.stack.pop()
                self.stack.push('result')  # Push dummy result
            else:
                # Invalid token
                return False
        
        # Should have exactly one element in stack
        return self.stack.size() == 1
    
    def tokenize_infix(self, expression: str) -> list:
        """
        Tokenize an infix expression into operands and operators.
        
        Args:
            expression: Infix expression to tokenize
            
        Returns:
            List of tokens
        """
        tokens = []
        current_number = ""
        
        for char in expression:
            if char.isspace():
                if current_number:
                    tokens.append(current_number)
                    current_number = ""
                continue
            if char.isdigit():
                current_number += char
            else:
                if current_number:
                    tokens.append(current_number)
                    current_number = ""
                if char in self.OPERATORS or char in '()' or char.isalpha():
                    tokens.append(char)
        
        if current_number:
            tokens.append(current_number)
        
        return tokens
