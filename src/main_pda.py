"""
Main demonstration program for Pushdown Automata (PDA)
Shows expression validation and notation conversion
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pda.expression_pda import ExpressionPDA
from pda.infix_parser import InfixParser
from pda.postfix_parser import PostfixParser
from pda.prefix_parser import PrefixParser


def print_header(title: str) -> None:
    """Print a formatted section header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def print_separator() -> None:
    """Print a separator line."""
    print("-" * 70)


def demo_expression_validation():
    """Demonstrate expression validation."""
    print_header("PUSHDOWN AUTOMATA - EXPRESSION VALIDATION")
    
    pda = ExpressionPDA()
    
    test_cases = [
        ("Infix", "3+4*2", "validate_infix"),
        ("Infix", "(3+4)*2", "validate_infix"),
        ("Infix", "a+b*c-d/e", "validate_infix"),
        ("Infix", "3++4", "validate_infix"),  # Invalid
        ("Postfix", "3 4 2 * +", "validate_postfix"),
        ("Postfix", "3 4 + 2 *", "validate_postfix"),
        ("Postfix", "3 4 +", "validate_postfix"),
        ("Postfix", "3 4 + +", "validate_postfix"),  # Invalid
        ("Prefix", "+ 3 * 4 2", "validate_prefix"),
        ("Prefix", "* + 3 4 2", "validate_prefix"),
        ("Prefix", "+ 3 4", "validate_prefix"),
        ("Prefix", "+ + 3 4", "validate_prefix"),  # Invalid
    ]
    
    for notation, expression, method in test_cases:
        validator = getattr(pda, method)
        is_valid = validator(expression)
        status = "✓ VALID" if is_valid else "✗ INVALID"
        print(f"\n{notation:10} | {expression:20} | {status}")


def demo_infix_conversions():
    """Demonstrate conversions from infix notation."""
    print_header("INFIX NOTATION CONVERSIONS")
    
    parser = InfixParser()
    
    test_expressions = [
        "3+4*2",
        "(3+4)*2",
        "a+b*c-d/e",
        "2+3*4-5/6",
        "((a+b)*c-d)/e",
    ]
    
    for infix_expr in test_expressions:
        print(f"\n{'Input (Infix):':<20} {infix_expr}")
        print_separator()
        
        try:
            postfix = parser.to_postfix(infix_expr)
            print(f"{'→ Postfix:':<20} {postfix}")
            
            prefix = parser.to_prefix(infix_expr)
            print(f"{'→ Prefix:':<20} {prefix}")
        except ValueError as e:
            print(f"Error: {e}")


def demo_postfix_conversions():
    """Demonstrate conversions from postfix notation."""
    print_header("POSTFIX NOTATION CONVERSIONS")
    
    parser = PostfixParser()
    
    test_expressions = [
        "3 4 2 * +",
        "3 4 + 2 *",
        "a b + c * d e / -",
    ]
    
    for postfix_expr in test_expressions:
        print(f"\n{'Input (Postfix):':<20} {postfix_expr}")
        print_separator()
        
        try:
            infix = parser.to_infix(postfix_expr)
            print(f"{'→ Infix:':<20} {infix}")
            
            prefix = parser.to_prefix(postfix_expr)
            print(f"{'→ Prefix:':<20} {prefix}")
        except ValueError as e:
            print(f"Error: {e}")


def demo_prefix_conversions():
    """Demonstrate conversions from prefix notation."""
    print_header("PREFIX NOTATION CONVERSIONS")
    
    parser = PrefixParser()
    
    test_expressions = [
        "+ 3 * 4 2",
        "* + 3 4 2",
        "- * + a b c / d e",
    ]
    
    for prefix_expr in test_expressions:
        print(f"\n{'Input (Prefix):':<20} {prefix_expr}")
        print_separator()
        
        try:
            infix = parser.to_infix(prefix_expr)
            print(f"{'→ Infix:':<20} {infix}")
            
            postfix = parser.to_postfix(prefix_expr)
            print(f"{'→ Postfix:':<20} {postfix}")
        except ValueError as e:
            print(f"Error: {e}")


def demo_complete_cycle():
    """Demonstrate a complete conversion cycle."""
    print_header("COMPLETE CONVERSION CYCLE")
    
    infix_parser = InfixParser()
    postfix_parser = PostfixParser()
    prefix_parser = PrefixParser()
    
    original = "3+4*2"
    
    print(f"\nOriginal (Infix): {original}")
    print_separator()
    
    # Infix → Postfix → Infix
    postfix = infix_parser.to_postfix(original)
    print(f"Step 1: Infix → Postfix     : {postfix}")
    
    back_to_infix = postfix_parser.to_infix(postfix)
    print(f"Step 2: Postfix → Infix     : {back_to_infix}")
    
    # Infix → Prefix → Infix
    prefix = infix_parser.to_prefix(original)
    print(f"Step 3: Infix → Prefix      : {prefix}")
    
    back_to_infix2 = prefix_parser.to_infix(prefix)
    print(f"Step 4: Prefix → Infix      : {back_to_infix2}")
    
    # Cross conversions
    print("\nCross-conversions:")
    postfix_to_prefix = postfix_parser.to_prefix(postfix)
    print(f"Postfix → Prefix            : {postfix_to_prefix}")
    
    prefix_to_postfix = prefix_parser.to_postfix(prefix)
    print(f"Prefix → Postfix            : {prefix_to_postfix}")


def interactive_mode():
    """Run interactive mode for user input."""
    print_header("INTERACTIVE MODE")
    print("\nEnter expressions to convert (or 'quit' to exit)")
    print("Format: <type> <expression>")
    print("Types: infix, postfix, prefix")
    print("\nExamples:")
    print("  infix 3+4*2")
    print("  postfix 3 4 2 * +")
    print("  prefix + 3 * 4 2")
    
    pda = ExpressionPDA()
    infix_parser = InfixParser()
    postfix_parser = PostfixParser()
    prefix_parser = PrefixParser()
    
    while True:
        print("\n" + "-" * 70)
        try:
            user_input = input("\nEnter: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\nExiting interactive mode. Goodbye!")
                break
            
            parts = user_input.split(maxsplit=1)
            if len(parts) != 2:
                print("Error: Invalid format. Use: <type> <expression>")
                continue
            
            notation_type, expression = parts
            notation_type = notation_type.lower()
            
            if notation_type == "infix":
                if not pda.validate_infix(expression):
                    print("✗ Invalid infix expression")
                    continue
                print(f"✓ Valid infix expression")
                postfix = infix_parser.to_postfix(expression)
                prefix = infix_parser.to_prefix(expression)
                print(f"→ Postfix: {postfix}")
                print(f"→ Prefix:  {prefix}")
                
            elif notation_type == "postfix":
                if not pda.validate_postfix(expression):
                    print("✗ Invalid postfix expression")
                    continue
                print(f"✓ Valid postfix expression")
                infix = postfix_parser.to_infix(expression)
                prefix = postfix_parser.to_prefix(expression)
                print(f"→ Infix:  {infix}")
                print(f"→ Prefix: {prefix}")
                
            elif notation_type == "prefix":
                if not pda.validate_prefix(expression):
                    print("✗ Invalid prefix expression")
                    continue
                print(f"✓ Valid prefix expression")
                infix = prefix_parser.to_infix(expression)
                postfix = prefix_parser.to_postfix(expression)
                print(f"→ Infix:   {infix}")
                print(f"→ Postfix: {postfix}")
                
            else:
                print(f"Error: Unknown type '{notation_type}'. Use: infix, postfix, or prefix")
                
        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\n\nInterrupted. Exiting...")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")


def main():
    """Main demonstration program."""
    print("\n" + "═" * 70)
    print("  🎓 PUSHDOWN AUTOMATA (PDA) DEMONSTRATION")
    print("  Expression Validator & Multi-Notation Converter")
    print("═" * 70)
    
    # Run all demonstrations
    demo_expression_validation()
    demo_infix_conversions()
    demo_postfix_conversions()
    demo_prefix_conversions()
    demo_complete_cycle()
    
    # Ask if user wants interactive mode
    print("\n" + "=" * 70)
    response = input("\nRun interactive mode? (y/n): ").strip().lower()
    if response in ['y', 'yes']:
        interactive_mode()
    
    print("\n" + "═" * 70)
    print("  Thank you for using the PDA demonstration!")
    print("═" * 70 + "\n")


if __name__ == "__main__":
    main()
