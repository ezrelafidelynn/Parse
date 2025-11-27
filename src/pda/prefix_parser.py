"""
Prefix Expression Parser
Converts prefix notation to infix and postfix notation
"""

from typing import List
from .stack_utils import Stack
from .expression_pda import ExpressionPDA
from .infix_parser import InfixParser


class PrefixParser:
    """
    Parser for converting prefix expressions to other notations.
    """
    
    def __init__(self):
        """Initialize the parser with PDA for validation."""
        self.pda = ExpressionPDA()
        self.infix_parser = InfixParser()
    
    def to_infix(self, prefix: str) -> str:
        """
        Convert prefix expression to infix notation.
        
        Algorithm:
        1. Create empty stack
        2. Process tokens from right to left:
           - If operand: push to stack
           - If operator: pop 2 operands, create (op1 operator op2), push result
        3. Final stack element is the infix expression
        
        Args:
            prefix: Prefix expression (e.g., "+ 3 * 4 2")
            
        Returns:
            Infix expression (e.g., "(3+(4*2))")
        """
        if not self.pda.validate_prefix(prefix):
            raise ValueError(f"Invalid prefix expression: {prefix}")
        
        tokens = prefix.split()
        stack = Stack()
        
        # Process from right to left for prefix
        for token in reversed(tokens):
            if self.pda.is_operand(token):
                stack.push(token)
            elif self.pda.is_operator(token):
                # Pop two operands (order is important!)
                operand1 = stack.pop()
                operand2 = stack.pop()
                
                # Create infix expression with parentheses
                infix_expr = f"({operand1}{token}{operand2})"
                stack.push(infix_expr)
        
        result = stack.pop()
        return result if result else ""
    
    def to_postfix(self, prefix: str) -> str:
        """
        Convert prefix expression to postfix notation.
        
        Algorithm:
        1. Create empty stack
        2. Process tokens from right to left:
           - If operand: push to stack
           - If operator: pop 2 operands, create "op1 op2 operator", push result
        3. Final stack element is the postfix expression
        
        Args:
            prefix: Prefix expression (e.g., "+ 3 * 4 2")
            
        Returns:
            Postfix expression (e.g., "3 4 2 * +")
        """
        if not self.pda.validate_prefix(prefix):
            raise ValueError(f"Invalid prefix expression: {prefix}")
        
        tokens = prefix.split()
        stack = Stack()
        
        # Process from right to left for prefix
        for token in reversed(tokens):
            if self.pda.is_operand(token):
                stack.push(token)
            elif self.pda.is_operator(token):
                # Pop two operands (order is important!)
                operand1 = stack.pop()
                operand2 = stack.pop()
                
                # Create postfix expression: op1 op2 operator
                postfix_expr = f"{operand1} {operand2} {token}"
                stack.push(postfix_expr)
        
        result = stack.pop()
        return result if result else ""
