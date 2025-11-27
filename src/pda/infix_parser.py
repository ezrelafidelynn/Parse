"""
Infix Expression Parser
Converts infix notation to postfix and prefix notation
Implements the Shunting Yard algorithm
"""

from typing import List
from .stack_utils import Stack
from .expression_pda import ExpressionPDA


class InfixParser:
    """
    Parser for converting infix expressions to other notations.
    Uses the Shunting Yard algorithm for conversion.
    """
    
    def __init__(self):
        """Initialize the parser with PDA for validation."""
        self.pda = ExpressionPDA()
    
    def to_postfix(self, infix: str) -> str:
        """
        Convert infix expression to postfix notation using Shunting Yard algorithm.
        
        Algorithm:
        1. Create empty stack for operators and output list
        2. For each token:
           - If operand: add to output
           - If operator: 
             * Pop operators with higher/equal precedence to output
             * Push current operator to stack
           - If '(': push to stack
           - If ')': pop until '(' found
        3. Pop remaining operators to output
        
        Args:
            infix: Infix expression (e.g., "3+4*2")
            
        Returns:
            Postfix expression (e.g., "3 4 2 * +")
        """
        if not self.pda.validate_infix(infix):
            raise ValueError(f"Invalid infix expression: {infix}")
        
        tokens = self.pda.tokenize_infix(infix)
        stack = Stack()
        output = []
        
        for token in tokens:
            if self.pda.is_operand(token):
                # Operand goes directly to output
                output.append(token)
            elif token == '(':
                # Left parenthesis goes to stack
                stack.push(token)
            elif token == ')':
                # Pop until matching '('
                while not stack.is_empty() and stack.peek() != '(':
                    output.append(stack.pop())
                if not stack.is_empty():
                    stack.pop()  # Remove '('
            elif self.pda.is_operator(token):
                # Pop operators with >= precedence
                while (not stack.is_empty() and 
                       stack.peek() != '(' and
                       self.pda.is_operator(stack.peek()) and
                       self.pda.get_precedence(stack.peek()) >= self.pda.get_precedence(token)):
                    output.append(stack.pop())
                stack.push(token)
        
        # Pop remaining operators
        while not stack.is_empty():
            output.append(stack.pop())
        
        return ' '.join(output)
    
    def to_prefix(self, infix: str) -> str:
        """
        Convert infix expression to prefix notation.
        
        Algorithm:
        1. Reverse the infix expression
        2. Swap '(' with ')' and vice versa
        3. Apply infix to postfix algorithm
        4. Reverse the result
        
        Args:
            infix: Infix expression (e.g., "3+4*2")
            
        Returns:
            Prefix expression (e.g., "+ 3 * 4 2")
        """
        if not self.pda.validate_infix(infix):
            raise ValueError(f"Invalid infix expression: {infix}")
        
        tokens = self.pda.tokenize_infix(infix)
        
        # Step 1: Reverse tokens and swap parentheses
        reversed_tokens = []
        for token in reversed(tokens):
            if token == '(':
                reversed_tokens.append(')')
            elif token == ')':
                reversed_tokens.append('(')
            else:
                reversed_tokens.append(token)
        
        # Step 2: Apply modified shunting yard
        stack = Stack()
        output = []
        
        for token in reversed_tokens:
            if self.pda.is_operand(token):
                output.append(token)
            elif token == '(':
                stack.push(token)
            elif token == ')':
                while not stack.is_empty() and stack.peek() != '(':
                    output.append(stack.pop())
                if not stack.is_empty():
                    stack.pop()  # Remove '('
            elif self.pda.is_operator(token):
                # Note: Use > instead of >= for prefix (right-to-left associativity)
                while (not stack.is_empty() and 
                       stack.peek() != '(' and
                       self.pda.is_operator(stack.peek()) and
                       self.pda.get_precedence(stack.peek()) > self.pda.get_precedence(token)):
                    output.append(stack.pop())
                stack.push(token)
        
        while not stack.is_empty():
            output.append(stack.pop())
        
        # Step 3: Reverse the output
        output.reverse()
        
        return ' '.join(output)
