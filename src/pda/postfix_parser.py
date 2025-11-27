"""
Postfix Expression Parser
Converts postfix notation to infix and prefix notation
"""

from typing import List
from .stack_utils import Stack
from .expression_pda import ExpressionPDA
from .infix_parser import InfixParser


class PostfixParser:
    """
    Parser for converting postfix expressions to other notations.
    """
    
    def __init__(self):
        """Initialize the parser with PDA for validation."""
        self.pda = ExpressionPDA()
        self.infix_parser = InfixParser()
    
    def to_infix(self, postfix: str) -> str:
        """
        Convert postfix expression to infix notation.
        
        Algorithm:
        1. Create empty stack
        2. For each token:
           - If operand: push to stack
           - If operator: pop 2 operands, create (op1 operator op2), push result
        3. Final stack element is the infix expression
        
        Args:
            postfix: Postfix expression (e.g., "3 4 2 * +")
            
        Returns:
            Infix expression (e.g., "(3+(4*2))")
        """
        if not self.pda.validate_postfix(postfix):
            raise ValueError(f"Invalid postfix expression: {postfix}")
        
        tokens = postfix.split()
        stack = Stack()
        
        for token in tokens:
            if self.pda.is_operand(token):
                stack.push(token)
            elif self.pda.is_operator(token):
                # Pop two operands (order matters!)
                operand2 = stack.pop()
                operand1 = stack.pop()
                
                # Create infix expression with parentheses
                infix_expr = f"({operand1}{token}{operand2})"
                stack.push(infix_expr)
        
        result = stack.pop()
        return result if result else ""
    
    def to_prefix(self, postfix: str) -> str:
        """
        Convert postfix expression to prefix notation.
        
        Algorithm:
        1. Convert postfix to infix
        2. Convert infix to prefix
        
        Args:
            postfix: Postfix expression (e.g., "3 4 2 * +")
            
        Returns:
            Prefix expression (e.g., "+ 3 * 4 2")
        """
        if not self.pda.validate_postfix(postfix):
            raise ValueError(f"Invalid postfix expression: {postfix}")
        
        tokens = postfix.split()
        stack = Stack()
        
        for token in tokens:
            if self.pda.is_operand(token):
                stack.push(token)
            elif self.pda.is_operator(token):
                # Pop two operands (order matters!)
                operand2 = stack.pop()
                operand1 = stack.pop()
                
                # Create prefix expression: operator operand1 operand2
                prefix_expr = f"{token} {operand1} {operand2}"
                stack.push(prefix_expr)
        
        result = stack.pop()
        return result if result else ""
