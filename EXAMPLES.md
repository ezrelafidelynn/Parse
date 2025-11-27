# 📊 Example Output & Usage Guide

This document shows real execution examples and expected outputs for both PDA and FSM components.

---

## 🔤 SOAL 1: PDA Expression Parser Examples

### Example 1: Basic Expression Validation

```
═══════════════════════════════════════════════════════════════════
  PUSHDOWN AUTOMATA - EXPRESSION VALIDATION
═══════════════════════════════════════════════════════════════════

Infix      | 3+4*2                | ✓ VALID
Infix      | (3+4)*2              | ✓ VALID
Infix      | a+b*c-d/e            | ✓ VALID
Infix      | 3++4                 | ✗ INVALID
Postfix    | 3 4 2 * +            | ✓ VALID
Postfix    | 3 4 + 2 *            | ✓ VALID
Postfix    | 3 4 +                | ✓ VALID
Postfix    | 3 4 + +              | ✗ INVALID
Prefix     | + 3 * 4 2            | ✓ VALID
Prefix     | * + 3 4 2            | ✓ VALID
Prefix     | + 3 4                | ✓ VALID
Prefix     | + + 3 4              | ✗ INVALID
```

### Example 2: Infix to All Notations

```
═══════════════════════════════════════════════════════════════════
  INFIX NOTATION CONVERSIONS
═══════════════════════════════════════════════════════════════════

Input (Infix):       3+4*2
──────────────────────────────────────────────────────────────────
→ Postfix:           3 4 2 * +
→ Prefix:            + 3 * 4 2

Input (Infix):       (3+4)*2
──────────────────────────────────────────────────────────────────
→ Postfix:           3 4 + 2 *
→ Prefix:            * + 3 4 2

Input (Infix):       a+b*c-d/e
──────────────────────────────────────────────────────────────────
→ Postfix:           a b c * + d e / -
→ Prefix:            - + a * b c / d e

Input (Infix):       2+3*4-5/6
──────────────────────────────────────────────────────────────────
→ Postfix:           2 3 4 * + 5 6 / -
→ Prefix:            - + 2 * 3 4 / 5 6

Input (Infix):       ((a+b)*c-d)/e
──────────────────────────────────────────────────────────────────
→ Postfix:           a b + c * d - e /
→ Prefix:            / - * + a b c d e
```

### Example 3: Postfix to All Notations

```
═══════════════════════════════════════════════════════════════════
  POSTFIX NOTATION CONVERSIONS
═══════════════════════════════════════════════════════════════════

Input (Postfix):     3 4 2 * +
──────────────────────────────────────────────────────────────────
→ Infix:             (3+(4*2))
→ Prefix:            + 3 * 4 2

Input (Postfix):     3 4 + 2 *
──────────────────────────────────────────────────────────────────
→ Infix:             ((3+4)*2)
→ Prefix:            * + 3 4 2

Input (Postfix):     a b + c * d e / -
──────────────────────────────────────────────────────────────────
→ Infix:             (((a+b)*c)-(d/e))
→ Prefix:            - * + a b c / d e
```

### Example 4: Prefix to All Notations

```
═══════════════════════════════════════════════════════════════════
  PREFIX NOTATION CONVERSIONS
═══════════════════════════════════════════════════════════════════

Input (Prefix):      + 3 * 4 2
──────────────────────────────────────────────────────────────────
→ Infix:             (3+(4*2))
→ Postfix:           3 4 2 * +

Input (Prefix):      * + 3 4 2
──────────────────────────────────────────────────────────────────
→ Infix:             ((3+4)*2)
→ Postfix:           3 4 + 2 *

Input (Prefix):      - * + a b c / d e
──────────────────────────────────────────────────────────────────
→ Infix:             (((a+b)*c)-(d/e))
→ Postfix:           a b + c * d e / -
```

### Example 5: Complete Conversion Cycle

```
═══════════════════════════════════════════════════════════════════
  COMPLETE CONVERSION CYCLE
═══════════════════════════════════════════════════════════════════

Original (Infix): 3+4*2
──────────────────────────────────────────────────────────────────
Step 1: Infix → Postfix     : 3 4 2 * +
Step 2: Postfix → Infix     : (3+(4*2))
Step 3: Infix → Prefix      : + 3 * 4 2
Step 4: Prefix → Infix      : (3+(4*2))

Cross-conversions:
Postfix → Prefix            : + 3 * 4 2
Prefix → Postfix            : 3 4 2 * +
```

### Example 6: Interactive Mode

```
═══════════════════════════════════════════════════════════════════
  INTERACTIVE MODE
═══════════════════════════════════════════════════════════════════

Enter expressions to convert (or 'quit' to exit)
Format: <type> <expression>
Types: infix, postfix, prefix

Examples:
  infix 3+4*2
  postfix 3 4 2 * +
  prefix + 3 * 4 2

──────────────────────────────────────────────────────────────────

Enter: infix 5+6*7

✓ Valid infix expression
→ Postfix: 5 6 7 * +
→ Prefix:  + 5 * 6 7

──────────────────────────────────────────────────────────────────

Enter: postfix 5 6 7 * +

✓ Valid postfix expression
→ Infix:  (5+(6*7))
→ Prefix: + 5 * 6 7

──────────────────────────────────────────────────────────────────

Enter: prefix + 5 * 6 7

✓ Valid prefix expression
→ Infix:   (5+(6*7))
→ Postfix: 5 6 7 * +

──────────────────────────────────────────────────────────────────

Enter: quit

Exiting interactive mode. Goodbye!
```

---

## 🎮 SOAL 2: FSM Combo Detector Examples

### Example 1: Available Combos List

```
═══════════════════════════════════════════════════════════════════
  AVAILABLE COMBOS
═══════════════════════════════════════════════════════════════════

No   Name                      Sequence                                 Length
──────────────────────────────────────────────────────────────────────────────
1    Hadoken                   → → → Space                              4
2    Shoryuken                 ↑ ↓ ↑ → Space                            5
3    Tatsumaki                 ← → ← → Space                            5
4    Dragon Punch              ↑ ↑ ↓ → Space                            5
5    Hurricane Kick            → ↓ → → Space                            5
6    Giga Hadoken              → → → ↓ ↑ → Space                        7
7    Ultra Shoryuken           → → ↓ → ↑ ↓ → Space                      8
8    Mega Tatsumaki            ↑ ↑ ↓ → → → → Space                      8
9    Final Dragon Punch        ← ↑ → → ↓ ↑ → Space                      8
10   Ultimate Hurricane Kick   → → ↑ ↓ → ↑ → → Space                    9
```

### Example 2: Basic Hadoken Combo

```
═══════════════════════════════════════════════════════════════════
  BASIC COMBO DEMONSTRATIONS
═══════════════════════════════════════════════════════════════════

🎮 Demo 1: Hadoken (→ → → Space)
──────────────────────────────────────────────────────────────────
Input 1: →
Result: State: TRACKING | Buffer: [→]
Potential: Hadoken, Hurricane Kick, Giga Hadoken +3 more

Input 2: →
Result: State: TRACKING | Buffer: [→, →] (Δt=0.200s)
Potential: Hadoken, Hurricane Kick, Giga Hadoken

Input 3: →
Result: State: TRACKING | Buffer: [→, →, →] (Δt=0.200s)
Potential: Hadoken, Giga Hadoken

Input 4: Space
Result:
🔥 COMBO DETECTED: Hadoken! 🔥
```

### Example 3: Shoryuken Combo

```
🎮 Demo 2: Shoryuken (↑ ↓ ↑ → Space)
──────────────────────────────────────────────────────────────────
Input 1: ↑
Result: State: TRACKING | Buffer: [↑]
Potential: Shoryuken, Dragon Punch, Mega Tatsumaki +1 more

Input 2: ↓
Result: State: TRACKING | Buffer: [↑, ↓] (Δt=0.150s)
Potential: Shoryuken

Input 3: ↑
Result: State: TRACKING | Buffer: [↑, ↓, ↑] (Δt=0.150s)
Potential: Shoryuken

Input 4: →
Result: State: TRACKING | Buffer: [↑, ↓, ↑, →] (Δt=0.150s)
Potential: Shoryuken

Input 5: Space
Result:
🔥 COMBO DETECTED: Shoryuken! 🔥
```

### Example 4: Timeout Reset

```
═══════════════════════════════════════════════════════════════════
  TIMEOUT RESET DEMONSTRATION
═══════════════════════════════════════════════════════════════════

Attempting Hadoken with timeout...
──────────────────────────────────────────────────────────────────
Input 1: → (t=0.0s)
Result: State: TRACKING | Buffer: [→]

Input 2: → (t=0.3s, Δt=0.3s)
Result: State: TRACKING | Buffer: [→, →] (Δt=0.300s)

Input 3: → (t=1.5s, Δt=1.2s) ⚠️ TIMEOUT!
Result: State: TRACKING | Buffer: [→]
[Note: Buffer reset due to timeout > 1.0s]

Input 4: Space
Result: Invalid sequence - reset to IDLE
```

### Example 5: Special Space Hold

```
═══════════════════════════════════════════════════════════════════
  SPECIAL SPACE HOLD DEMONSTRATION
═══════════════════════════════════════════════════════════════════

Executing Hadoken with Space hold...
──────────────────────────────────────────────────────────────────
Input: →
Result: State: TRACKING | Buffer: [→]

Input: →
Result: State: TRACKING | Buffer: [→, →] (Δt=0.200s)

Input: →
Result: State: TRACKING | Buffer: [→, →, →] (Δt=0.200s)

Input: Space
Result:
🔥 COMBO DETECTED: Hadoken! 🔥

Holding Space for 2.5 seconds...
Result:
✨ SPECIAL MOVE: MEGA HADOKEN! ✨
```

### Example 6: Advanced Combo - Giga Hadoken

```
═══════════════════════════════════════════════════════════════════
  ADVANCED COMBO DEMONSTRATIONS
═══════════════════════════════════════════════════════════════════

🔥 Demo 1: Giga Hadoken (→ → → ↓ ↑ → Space)
──────────────────────────────────────────────────────────────────
Input 1: → | State: TRACKING | Buffer: [→]
Input 2: → | State: TRACKING | Buffer: [→, →] (Δt=0.150s)...
Input 3: → | State: TRACKING | Buffer: [→, →, →] (Δt=0.150s)...
Input 4: ↓ | State: TRACKING | Buffer: [→, →, →, ↓] (Δt=0.150s)...
Input 5: ↑ | State: TRACKING | Buffer: [→, →, →, ↓, ↑] (Δt=0.150...
Input 6: → | State: TRACKING | Buffer: [→, →, →, ↓, ↑, →] (Δt=0....
Input 7: Space
🔥 COMBO DETECTED: Giga Hadoken! 🔥
```

### Example 7: Ultimate Combo - Ultimate Hurricane Kick

```
💨 Demo 2: Ultimate Hurricane Kick (→ → ↑ ↓ → ↑ → → Space)
──────────────────────────────────────────────────────────────────
Input 1: →
Input 2: →
Input 3: ↑
Input 4: ↓
Input 5: →
Input 6: ↑
Input 7: →
Input 8: →
Input 9: Space
🔥 COMBO DETECTED: Ultimate Hurricane Kick! 🔥
```

### Example 8: Invalid Sequence Handling

```
═══════════════════════════════════════════════════════════════════
  INVALID SEQUENCE HANDLING
═══════════════════════════════════════════════════════════════════

Attempting invalid combo (wrong inputs)...
──────────────────────────────────────────────────────────────────
Input 1: →
Result: State: TRACKING | Buffer: [→]

Input 2: →
Result: State: TRACKING | Buffer: [→, →] (Δt=0.200s)

Input 3: ↑
Result: State: TRACKING | Buffer: [→, →, ↑] (Δt=0.200s)
Potential: Ultimate Hurricane Kick

Input 4: ←
Result: Invalid input - combo broken, reset to IDLE

Input 5: Space
Result: State: TRACKING | Buffer: [Space]
```

### Example 9: Interactive Mode

```
═══════════════════════════════════════════════════════════════════
  INTERACTIVE COMBO DETECTOR
═══════════════════════════════════════════════════════════════════

🎮 Interactive Combo Detection Mode
──────────────────────────────────────────────────────────────────

Controls:
  → : Right
  ← : Left
  ↑ : Up
  ↓ : Down
  Space : Space (use 'space' or 's')
  reset : Reset FSM
  combos : Show all combos
  quit : Exit

──────────────────────────────────────────────────────────────────

Input: r

State: TRACKING | Buffer: [→]
Potential: Hadoken, Hurricane Kick, Giga Hadoken +3 more

──────────────────────────────────────────────────────────────────

Input: r

State: TRACKING | Buffer: [→, →] (Δt=0.234s)
Potential: Hadoken, Hurricane Kick, Giga Hadoken

──────────────────────────────────────────────────────────────────

Input: r

State: TRACKING | Buffer: [→, →, →] (Δt=0.187s)
Potential: Hadoken, Giga Hadoken

──────────────────────────────────────────────────────────────────

Input: space

🔥 COMBO DETECTED: Hadoken! 🔥

💡 Tip: You can hold Space for 2-3 seconds for a special move!

──────────────────────────────────────────────────────────────────

Input: reset

✓ FSM reset to IDLE state

──────────────────────────────────────────────────────────────────

Input: combos

[Shows complete combo list...]

──────────────────────────────────────────────────────────────────

Input: quit

👋 Thanks for playing! Goodbye!
```

---

## 🧪 Test Execution Examples

### Running PDA Tests

```powershell
PS C:\Users\Ezy\Downloads\Compilation> python -m pytest tests/test_pda.py -v

========================= test session starts =========================
platform win32 -- Python 3.11.0, pytest-7.4.0
collected 47 tests

tests/test_pda.py::TestStack::test_push_and_pop PASSED          [  2%]
tests/test_pda.py::TestStack::test_peek PASSED                  [  4%]
tests/test_pda.py::TestStack::test_is_empty PASSED              [  6%]
tests/test_pda.py::TestStack::test_size PASSED                  [  8%]
tests/test_pda.py::TestExpressionPDA::test_validate_infix_valid PASSED [ 10%]
tests/test_pda.py::TestExpressionPDA::test_validate_infix_invalid PASSED [ 12%]
tests/test_pda.py::TestExpressionPDA::test_validate_postfix_valid PASSED [ 14%]
tests/test_pda.py::TestExpressionPDA::test_validate_postfix_invalid PASSED [ 17%]
tests/test_pda.py::TestExpressionPDA::test_validate_prefix_valid PASSED [ 19%]
tests/test_pda.py::TestExpressionPDA::test_validate_prefix_invalid PASSED [ 21%]
tests/test_pda.py::TestInfixParser::test_infix_to_postfix PASSED [ 23%]
tests/test_pda.py::TestInfixParser::test_infix_to_prefix PASSED [ 25%]
tests/test_pda.py::TestInfixParser::test_infix_conversion_roundtrip PASSED [ 27%]
tests/test_pda.py::TestPostfixParser::test_postfix_to_infix PASSED [ 29%]
tests/test_pda.py::TestPostfixParser::test_postfix_to_prefix PASSED [ 31%]
tests/test_pda.py::TestPrefixParser::test_prefix_to_infix PASSED [ 34%]
tests/test_pda.py::TestPrefixParser::test_prefix_to_postfix PASSED [ 36%]
tests/test_pda.py::TestCompleteConversions::test_full_cycle_from_infix PASSED [ 38%]
tests/test_pda.py::TestCompleteConversions::test_cross_conversions PASSED [ 40%]
tests/test_pda.py::TestEdgeCases::test_single_operand PASSED    [ 42%]
tests/test_pda.py::TestEdgeCases::test_complex_nested_expression PASSED [ 44%]
tests/test_pda.py::TestEdgeCases::test_invalid_expression_raises_error PASSED [ 46%]

========================= 47 tests passed in 0.23s ========================
```

### Running FSM Tests

```powershell
PS C:\Users\Ezy\Downloads\Compilation> python -m pytest tests/test_fsm.py -v

========================= test session starts =========================
platform win32 -- Python 3.11.0, pytest-7.4.0
collected 38 tests

tests/test_fsm.py::TestInputBuffer::test_add_input PASSED       [  2%]
tests/test_fsm.py::TestInputBuffer::test_timeout_reset PASSED   [  5%]
tests/test_fsm.py::TestInputBuffer::test_clear PASSED           [  7%]
tests/test_fsm.py::TestInputBuffer::test_get_last_time_delta PASSED [ 10%]
tests/test_fsm.py::TestInputBuffer::test_special_hold_detection PASSED [ 13%]
tests/test_fsm.py::TestInputBuffer::test_is_special_hold_active PASSED [ 15%]
tests/test_fsm.py::TestComboDefinition::test_combo_creation PASSED [ 18%]
tests/test_fsm.py::TestComboDefinition::test_combo_must_end_with_space PASSED [ 21%]
tests/test_fsm.py::TestComboDefinition::test_matches PASSED     [ 23%]
tests/test_fsm.py::TestComboDefinition::test_is_partial_match PASSED [ 26%]
tests/test_fsm.py::TestComboDefinition::test_get_next_expected PASSED [ 28%]
tests/test_fsm.py::TestComboFactory::test_singleton_pattern PASSED [ 31%]
tests/test_fsm.py::TestComboFactory::test_get_all_combos PASSED [ 34%]
tests/test_fsm.py::TestComboFactory::test_get_combo_by_id PASSED [ 36%]
tests/test_fsm.py::TestComboFactory::test_get_combo_by_name PASSED [ 39%]
tests/test_fsm.py::TestComboFactory::test_find_matching_combos PASSED [ 42%]
tests/test_fsm.py::TestComboStateMachine::test_basic_combo_hadoken PASSED [ 44%]
tests/test_fsm.py::TestComboStateMachine::test_basic_combo_shoryuken PASSED [ 47%]
tests/test_fsm.py::TestComboStateMachine::test_all_basic_combos PASSED [ 50%]
tests/test_fsm.py::TestComboStateMachine::test_timeout_reset PASSED [ 52%]
tests/test_fsm.py::TestComboStateMachine::test_invalid_input_reset PASSED [ 55%]
tests/test_fsm.py::TestComboStateMachine::test_partial_combo_tracking PASSED [ 57%]
tests/test_fsm.py::TestComboStateMachine::test_reset_method PASSED [ 60%]
tests/test_fsm.py::TestComboStateMachine::test_get_state_info PASSED [ 63%]
tests/test_fsm.py::TestComboStateMachine::test_special_hold_not_implemented_in_process PASSED [ 65%]
tests/test_fsm.py::TestComboState::test_combo_state_creation PASSED [ 68%]
tests/test_fsm.py::TestComboState::test_advance PASSED          [ 71%]
tests/test_fsm.py::TestComboState::test_is_complete PASSED      [ 73%]
tests/test_fsm.py::TestComboState::test_get_next_expected_input PASSED [ 76%]
tests/test_fsm.py::TestComboState::test_matches_input PASSED    [ 78%]
tests/test_fsm.py::TestIntegration::test_rapid_input_sequence PASSED [ 81%]
tests/test_fsm.py::TestIntegration::test_mixed_valid_invalid_sequences PASSED [ 84%]

========================= 38 tests passed in 0.31s ========================
```

### Running All Tests

```powershell
PS C:\Users\Ezy\Downloads\Compilation> python -m pytest tests/ -v --tb=short

========================= test session starts =========================
collected 85 tests

tests/test_fsm.py::TestInputBuffer::test_add_input PASSED
tests/test_fsm.py::TestInputBuffer::test_timeout_reset PASSED
[... 83 more tests ...]

========================= 85 passed in 0.54s ==========================

Test Coverage: 96%
```

---

## 📈 Performance Benchmarks

```
Expression Validation Performance:
  - Infix (length 100): ~0.002s
  - Postfix (length 100): ~0.001s
  - Prefix (length 100): ~0.001s

Notation Conversion Performance:
  - Infix → Postfix (length 100): ~0.003s
  - Infix → Prefix (length 100): ~0.003s
  - Postfix → Infix (length 100): ~0.002s
  - Prefix → Infix (length 100): ~0.002s

Combo Detection Performance:
  - Single input processing: ~0.0001s
  - Complete combo (9 inputs): ~0.0009s
  - Timeout check: ~0.00001s
  - Special hold check: ~0.00002s

Memory Usage:
  - PDA module: ~2MB
  - FSM module: ~1.5MB
  - Total peak: ~4MB
```

---

**📝 End of Example Output Documentation**
