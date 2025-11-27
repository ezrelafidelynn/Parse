"""
Stack utility class for PDA operations
Implements basic stack operations with type safety
"""

from typing import Any, List, Optional


class Stack:
    """
    Generic stack implementation for PDA operations.
    Supports push, pop, peek, and empty check operations.
    """
    
    def __init__(self):
        """Initialize an empty stack."""
        self._items: List[Any] = []
    
    def push(self, item: Any) -> None:
        """
        Push an item onto the stack.
        
        Args:
            item: The item to push onto the stack
        """
        self._items.append(item)
    
    def pop(self) -> Optional[Any]:
        """
        Pop and return the top item from the stack.
        
        Returns:
            The top item, or None if stack is empty
        """
        if self.is_empty():
            return None
        return self._items.pop()
    
    def peek(self) -> Optional[Any]:
        """
        Return the top item without removing it.
        
        Returns:
            The top item, or None if stack is empty
        """
        if self.is_empty():
            return None
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """
        Check if the stack is empty.
        
        Returns:
            True if stack is empty, False otherwise
        """
        return len(self._items) == 0
    
    def size(self) -> int:
        """
        Return the number of items in the stack.
        
        Returns:
            The size of the stack
        """
        return len(self._items)
    
    def clear(self) -> None:
        """Clear all items from the stack."""
        self._items.clear()
    
    def __str__(self) -> str:
        """String representation of the stack."""
        return f"Stack({self._items})"
    
    def __repr__(self) -> str:
        """Detailed representation of the stack."""
        return f"Stack(size={len(self._items)}, items={self._items})"
