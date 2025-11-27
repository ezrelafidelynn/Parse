# 📊 Comprehensive Diagrams Documentation

This document contains all diagrams for the Automata Assignment project.

---

## 📚 Table of Contents

1. [PDA Diagrams](#pda-diagrams)
   - State Diagram
   - Stack Transition Flow
   - Complete State Transition Table
2. [FSM Diagrams](#fsm-diagrams)
   - All Combo State Machines
   - Timing Logic Flowchart
3. [UML Class Diagrams](#uml-class-diagrams)
   - PDA Architecture
   - FSM Architecture
4. [Sequence Diagrams](#sequence-diagrams)

---

## 🔄 PDA DIAGRAMS

### PDA State Diagram (Complete)

```mermaid
stateDiagram-v2
    [*] --> q0: Initialize

    note right of q0
        Initial State
        Stack: [Z0]
    end note

    q0 --> q1: digit/Push(digit)
    q0 --> q1: '('/Push'('

    note right of q1
        Reading State
        Building expression
    end note

    q1 --> q1: digit/Push(digit)
    q1 --> q2: operator/Check precedence
    q1 --> q1: ')'/Pop until '('

    note right of q2
        Operator State
        Validate & process
    end note

    q2 --> q1: operand/Continue

    q1 --> q3: ε (end)/Check stack

    note right of q3
        Final State
        Stack should be balanced
    end note

    q3 --> [*]: Accept (Valid)

    q0 --> qError: Invalid char
    q1 --> qError: Unbalanced
    q2 --> qError: Invalid op
    q3 --> qError: Stack not empty

    note right of qError
        Error State
        Reject expression
    end note

    qError --> [*]: Reject
```

### PDA Stack Transition Flowchart

```mermaid
flowchart TD
    Start([Start: Empty Stack Z0]) --> ReadToken{Read Token}

    ReadToken -->|Operand| PushOperand[Push Operand to Stack]
    PushOperand --> ReadToken

    ReadToken -->|Left Paren| PushParen[Push '(' to Stack]
    PushParen --> ReadToken

    ReadToken -->|Right Paren| PopUntilMatch{Pop until '('}
    PopUntilMatch -->|Found '('| PopMatch[Remove '(']
    PopMatch --> ReadToken
    PopUntilMatch -->|Not found| Error1[Error: Unbalanced]

    ReadToken -->|Operator| CheckPrec{Check Precedence}
    CheckPrec -->|Higher/Equal on stack| PopOp[Pop operator]
    PopOp --> CheckPrec
    CheckPrec -->|Lower or empty| PushOp[Push operator]
    PushOp --> ReadToken

    ReadToken -->|End of Input| CheckStack{Stack Empty?}
    CheckStack -->|Yes| Accept([Accept: Valid Expression])
    CheckStack -->|No| PopRemaining[Pop Remaining Operators]
    PopRemaining --> CheckFinal{Only operands left?}
    CheckFinal -->|Yes| Accept
    CheckFinal -->|No| Error2[Error: Invalid Expression]

    Error1 --> Reject([Reject])
    Error2 --> Reject
```

### Infix to Postfix Conversion Algorithm Flow

```mermaid
flowchart LR
    subgraph "Shunting Yard Algorithm"
        A[Scan Token] --> B{Token Type?}

        B -->|Operand| C[Output to Result]
        C --> A

        B -->|'('| D[Push to Stack]
        D --> A

        B -->|')'| E[Pop until '(']
        E --> A

        B -->|Operator| F{Compare Precedence}
        F -->|Stack Top >= Current| G[Pop to Output]
        G --> F
        F -->|Stack Top < Current| H[Push to Stack]
        H --> A

        B -->|End| I[Pop All to Output]
        I --> J[Done]
    end
```

---

## 🎮 FSM DIAGRAMS

### Combo 1: Hadoken (→ → → Space)

```mermaid
stateDiagram-v2
    [*] --> IDLE

    IDLE --> H1: → (Δt<1s)
    H1 --> H2: → (Δt<1s)
    H2 --> H3: → (Δt<1s)
    H3 --> HADOKEN: Space (Δt<1s)

    HADOKEN --> SPECIAL: Space held 2-3s
    HADOKEN --> [*]: Release
    SPECIAL --> [*]: MEGA HADOKEN!

    H1 --> IDLE: Δt>1s OR wrong input
    H2 --> IDLE: Δt>1s OR wrong input
    H3 --> IDLE: Δt>1s OR wrong input
```

### Combo 2: Shoryuken (↑ ↓ ↑ → Space)

```mermaid
stateDiagram-v2
    [*] --> IDLE

    IDLE --> S1: ↑
    S1 --> S2: ↓ (Δt<1s)
    S2 --> S3: ↑ (Δt<1s)
    S3 --> S4: → (Δt<1s)
    S4 --> SHORYUKEN: Space (Δt<1s)

    SHORYUKEN --> [*]: Combo Triggered!

    S1 --> IDLE: Timeout/Wrong
    S2 --> IDLE: Timeout/Wrong
    S3 --> IDLE: Timeout/Wrong
    S4 --> IDLE: Timeout/Wrong
```

### Complete FSM Timing Logic

```mermaid
flowchart TD
    Start([Input Received]) --> GetTime[Get Current Timestamp]
    GetTime --> CalcDelta{Calculate Δt from last input}

    CalcDelta -->|First Input| AddToBuffer[Add to Buffer]
    CalcDelta -->|Δt > 1.0s| Timeout[TIMEOUT!]
    CalcDelta -->|Δt ≤ 1.0s| ValidTiming[Valid Timing]

    Timeout --> ResetBuffer[Clear Buffer]
    ResetBuffer --> AddToBuffer

    ValidTiming --> AddToBuffer
    AddToBuffer --> MatchCombo{Check All Combos}

    MatchCombo -->|No Match| CheckPartial{Partial Match?}
    CheckPartial -->|No| ResetToIdle[Reset to IDLE]
    CheckPartial -->|Yes| Track[State: TRACKING]

    MatchCombo -->|Full Match| TriggerCombo[🔥 TRIGGER COMBO!]

    TriggerCombo --> CheckHold{Check Space Hold}
    CheckHold -->|Not held| NormalCombo[Normal Combo]
    CheckHold -->|Held 2-3s| SpecialCombo[✨ SPECIAL MOVE!]

    Track --> WaitNext[Wait for Next Input]
    NormalCombo --> Done[Reset]
    SpecialCombo --> Done
    ResetToIdle --> Done
    WaitNext --> Done([Continue])
```

### All 10 Combos State Count Comparison

```mermaid
graph LR
    subgraph "Basic Combos (4-5 states)"
        C1[Hadoken<br/>4 states]
        C2[Shoryuken<br/>6 states]
        C3[Tatsumaki<br/>5 states]
        C4[Dragon Punch<br/>5 states]
        C5[Hurricane Kick<br/>5 states]
    end

    subgraph "Advanced Combos (7-8 states)"
        C6[Giga Hadoken<br/>7 states]
        C7[Ultra Shoryuken<br/>8 states]
        C8[Mega Tatsumaki<br/>8 states]
    end

    subgraph "Ultimate Combos (8-9 states)"
        C9[Final Dragon Punch<br/>8 states]
        C10[Ultimate Hurricane<br/>9 states]
    end
```

---

## 🏗️ UML CLASS DIAGRAMS

### Complete PDA Architecture

```mermaid
classDiagram
    class ExpressionPDA {
        -Stack stack
        -string current_state
        -Set~string~ OPERATORS
        -Dict PRECEDENCE
        +validate_infix(expression: string) bool
        +validate_postfix(expression: string) bool
        +validate_prefix(expression: string) bool
        +is_operator(char: string) bool
        +is_operand(char: string) bool
        +get_precedence(op: string) int
        +tokenize_infix(expression: string) list
    }

    class Stack {
        -List~Any~ _items
        +push(item: Any) void
        +pop() Any
        +peek() Any
        +is_empty() bool
        +size() int
        +clear() void
    }

    class InfixParser {
        -ExpressionPDA pda
        +to_postfix(infix: string) string
        +to_prefix(infix: string) string
        -shunting_yard(tokens: list) string
    }

    class PostfixParser {
        -ExpressionPDA pda
        -InfixParser infix_parser
        +to_infix(postfix: string) string
        +to_prefix(postfix: string) string
    }

    class PrefixParser {
        -ExpressionPDA pda
        -InfixParser infix_parser
        +to_infix(prefix: string) string
        +to_postfix(prefix: string) string
    }

    ExpressionPDA --> Stack : uses
    InfixParser --> ExpressionPDA : uses
    InfixParser --> Stack : uses
    PostfixParser --> ExpressionPDA : uses
    PostfixParser --> InfixParser : uses
    PrefixParser --> ExpressionPDA : uses
    PrefixParser --> InfixParser : uses

    note for ExpressionPDA "Core PDA validator\nImplements state transitions\nand stack operations"

    note for InfixParser "Strategy Pattern:\nDifferent conversion\nalgorithms"
```

### Complete FSM Architecture

```mermaid
classDiagram
    class ComboStateMachine {
        -State current_state
        -List~ComboDefinition~ combos
        -InputBuffer input_buffer
        -float timeout
        -ComboState active_combo
        -string last_combo_triggered
        +process_input(direction: string, timestamp: float) string
        +check_special_hold(current_time: float) string
        +reset() void
        -check_timeout(current_time: float) bool
        -match_combo(sequence: list, timestamp: float) string
        -trigger_combo(combo: ComboDefinition, timestamp: float) string
        +get_state_info() dict
    }

    class State {
        <<enumeration>>
        IDLE
        TRACKING
        FINAL
        SPECIAL
        ERROR
    }

    class ComboState {
        +int combo_id
        +string combo_name
        +list sequence
        +int position
        +State state
        +advance() void
        +reset() void
        +is_complete() bool
        +get_next_expected_input() string
        +matches_input(input: string) bool
        +get_progress() float
    }

    class ComboDefinition {
        +int id
        +string name
        +List~string~ sequence
        +length: int
        +state_count: int
        +matches(input_sequence: list) bool
        +get_next_expected(position: int) string
        +is_partial_match(input_sequence: list) bool
    }

    class ComboFactory {
        -static ComboFactory _instance
        -List~ComboDefinition~ _combos
        +get_all_combos() list
        +get_combo_by_id(id: int) ComboDefinition
        +get_combo_by_name(name: string) ComboDefinition
        +find_matching_combos(sequence: list) list
        -_initialize_combos() void
    }

    class InputBuffer {
        -List~TimestampedInput~ buffer
        -float last_input_time
        -float special_hold_start
        -float timeout
        +add_input(direction: string, timestamp: float) bool
        +get_sequence() list
        +clear() void
        +check_hold_duration(current_time: float) float
        +is_special_hold_active(current_time: float) bool
        +size() int
        +is_empty() bool
    }

    class TimestampedInput {
        +string direction
        +float timestamp
    }

    ComboStateMachine --> State : uses
    ComboStateMachine --> ComboState : tracks
    ComboStateMachine --> ComboDefinition : matches
    ComboStateMachine --> InputBuffer : manages
    ComboStateMachine --> ComboFactory : loads from
    InputBuffer --> TimestampedInput : contains
    ComboFactory --> ComboDefinition : creates

    note for ComboStateMachine "Singleton Pattern:\nSingle FSM instance"

    note for ComboFactory "Factory Pattern:\nCentralized combo creation"

    note for InputBuffer "Timing Manager:\nHandles timeout & hold logic"
```

### Design Patterns Applied

```mermaid
graph TB
    subgraph "Strategy Pattern"
        A[Context: Parser] --> B[Strategy: InfixParser]
        A --> C[Strategy: PostfixParser]
        A --> D[Strategy: PrefixParser]
    end

    subgraph "State Pattern"
        E[Context: FSM] --> F[State: IDLE]
        E --> G[State: TRACKING]
        E --> H[State: FINAL]
        E --> I[State: SPECIAL]
    end

    subgraph "Singleton Pattern"
        J[ComboFactory] -.creates once.-> K[Single Instance]
        L[ComboStateMachine] -.creates once.-> M[Single Instance]
    end

    subgraph "Factory Pattern"
        N[ComboFactory] --> O[ComboDefinition 1]
        N --> P[ComboDefinition 2]
        N --> Q[ComboDefinition ...]
    end
```

---

## 🔄 SEQUENCE DIAGRAMS

### PDA: Infix to Postfix Conversion Sequence

```mermaid
sequenceDiagram
    participant User
    participant InfixParser
    participant ExpressionPDA
    participant Stack

    User->>InfixParser: to_postfix("3+4*2")
    InfixParser->>ExpressionPDA: validate_infix("3+4*2")
    ExpressionPDA-->>InfixParser: True

    InfixParser->>ExpressionPDA: tokenize_infix("3+4*2")
    ExpressionPDA-->>InfixParser: ['3', '+', '4', '*', '2']

    loop For each token
        alt Token is operand
            InfixParser->>InfixParser: Add to output
        else Token is operator
            InfixParser->>Stack: peek()
            Stack-->>InfixParser: top operator
            InfixParser->>ExpressionPDA: get_precedence(op)
            alt Stack top >= current
                InfixParser->>Stack: pop()
                InfixParser->>InfixParser: Add to output
            else
                InfixParser->>Stack: push(operator)
            end
        end
    end

    InfixParser->>Stack: pop remaining
    InfixParser-->>User: "3 4 2 * +"
```

### FSM: Combo Detection Sequence

```mermaid
sequenceDiagram
    participant User
    participant FSM as ComboStateMachine
    participant Buffer as InputBuffer
    participant Factory as ComboFactory

    User->>FSM: process_input('→', t1)
    FSM->>Buffer: check_timeout(t1)
    Buffer-->>FSM: No timeout
    FSM->>Buffer: add_input('→', t1)
    FSM->>Factory: find_matching_combos(['→'])
    Factory-->>FSM: [Hadoken, Hurricane, ...]
    FSM-->>User: "State: TRACKING"

    User->>FSM: process_input('→', t2)
    FSM->>Buffer: check_timeout(t2)
    Buffer-->>FSM: Δt=0.2s (OK)
    FSM->>Buffer: add_input('→', t2)
    FSM->>Factory: find_matching_combos(['→','→'])
    Factory-->>FSM: [Hadoken, Hurricane, ...]
    FSM-->>User: "State: TRACKING"

    User->>FSM: process_input('→', t3)
    FSM->>Buffer: add_input('→', t3)
    FSM->>Factory: find_matching_combos(['→','→','→'])
    Factory-->>FSM: [Hadoken, Giga Hadoken, ...]
    FSM-->>User: "State: TRACKING"

    User->>FSM: process_input('Space', t4)
    FSM->>Buffer: add_input('Space', t4)
    FSM->>Factory: find_matching_combos(['→','→','→','Space'])
    Factory-->>FSM: [Hadoken]
    FSM->>FSM: trigger_combo(Hadoken)
    FSM-->>User: "🔥 COMBO: Hadoken!"

    opt Special Hold Check
        User->>FSM: check_special_hold(t4+2.5s)
        FSM->>Buffer: check_hold_duration()
        Buffer-->>FSM: 2.5s
        FSM-->>User: "✨ SPECIAL: MEGA HADOKEN!"
    end
```

---

## 📈 COMPLEXITY ANALYSIS DIAGRAMS

### Time Complexity Comparison

```mermaid
graph LR
    subgraph "PDA Operations"
        A[Validate: O n]
        B[Convert: O n]
        C[Tokenize: O n]
    end

    subgraph "FSM Operations"
        D[Process Input: O m]
        E[Match Combo: O m×k]
        F[Check Timeout: O 1]
    end

    style A fill:#90EE90
    style B fill:#90EE90
    style C fill:#90EE90
    style D fill:#87CEEB
    style E fill:#FFD700
    style F fill:#90EE90
```

### Space Complexity

```mermaid
pie title Space Complexity Distribution
    "PDA Stack" : 40
    "FSM Buffer" : 30
    "Combo Definitions" : 20
    "Parser Temp Data" : 10
```

---

## 🎯 SYSTEM ARCHITECTURE OVERVIEW

```mermaid
graph TB
    subgraph "User Interface Layer"
        UI1[main_pda.py]
        UI2[main_fsm.py]
    end

    subgraph "PDA Module"
        PDA1[ExpressionPDA]
        PDA2[InfixParser]
        PDA3[PostfixParser]
        PDA4[PrefixParser]
        PDA5[Stack]
    end

    subgraph "FSM Module"
        FSM1[ComboStateMachine]
        FSM2[ComboFactory]
        FSM3[ComboDefinition]
        FSM4[InputBuffer]
        FSM5[State]
    end

    subgraph "Testing Layer"
        TEST1[test_pda.py]
        TEST2[test_fsm.py]
    end

    UI1 --> PDA1
    UI1 --> PDA2
    UI1 --> PDA3
    UI1 --> PDA4

    UI2 --> FSM1
    UI2 --> FSM2

    PDA1 --> PDA5
    PDA2 --> PDA1
    PDA2 --> PDA5
    PDA3 --> PDA1
    PDA4 --> PDA1

    FSM1 --> FSM2
    FSM1 --> FSM4
    FSM1 --> FSM5
    FSM2 --> FSM3

    TEST1 --> PDA1
    TEST1 --> PDA2
    TEST1 --> PDA3
    TEST1 --> PDA4

    TEST2 --> FSM1
    TEST2 --> FSM2
    TEST2 --> FSM3
    TEST2 --> FSM4

    style UI1 fill:#FFB6C1
    style UI2 fill:#FFB6C1
    style TEST1 fill:#DDA0DD
    style TEST2 fill:#DDA0DD
```

---

**📝 End of Diagrams Documentation**
