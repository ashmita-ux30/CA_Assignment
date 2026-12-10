# CPU Register Organisation & RTL Simulator

An interactive **8-bit CPU Register Organisation and Register Transfer Language (RTL) Simulator** developed using Python and Tkinter. This project demonstrates CPU register operations, common bus architecture, ALU functionality, and clock-cycle-based instruction execution through a graphical interface.

## Features

- 8-bit CPU architecture with four general-purpose registers (R0, R1, R2, R3).
- 8-bit common bus for data transfer.
- Arithmetic Logic Unit (ALU) supporting arithmetic and logical operations.
- Temporary registers A and B for storing operands.
- Register-to-register data transfer.
- Step-by-step instruction execution.
- Complete instruction execution.
- Real-time CPU architecture visualization.
- RTL instruction preview.
- Clock-cycle counter and execution history.
- Binary representation of register values.
- Input validation and error handling.
- Automated unit testing.

## Project Structure

```text
CPU-RTL-Simulator/
│
├── cpu.py              # CPU architecture and ALU implementation
├── gui.py              # Graphical user interface
├── main.py             # Main application entry point
├── test_simulator.py   # Unit testing
└── README.md           # Project documentation
```

## Technologies Used

- **Python 3** – Core programming language
- **Tkinter** – Graphical User Interface
- **unittest** – Software testing

##  Installation and Execution

### Prerequisites

- Python 3.8 or above
- Tkinter (included with most standard Python installations)

### Steps to Run

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd CPU-RTL-Simulator
   ```

3. Run the application:

   ```bash
   python main.py
   ```

4. The CPU Register Organisation & RTL Simulator GUI will open.

## Supported Instructions

| Instruction | Description |
|---|---|
| MOV | Transfers data between registers |
| CLR | Clears the destination register |
| ADD | Addition |
| SUB | Subtraction |
| AND | Bitwise AND |
| OR | Bitwise OR |
| XOR | Bitwise XOR |
| NOT | Bitwise NOT |
| INC | Increment |
| DEC | Decrement |
| SHL | Shift Left |
| SHR | Shift Right |

## CPU Architecture

The simulator implements an 8-bit CPU datapath consisting of:

- **Register Bank:** Four general-purpose registers (R0–R3).
- **Common Bus:** Transfers data between registers and CPU components.
- **Temporary Registers:** Registers A and B store operands for ALU operations.
- **ALU:** Performs arithmetic and logical operations.
- **Clock:** Tracks the execution of individual micro-operations.

### 8-Bit Data Representation

- Minimum value: 0
- Maximum value: 255
- Data width: 8 bits

The simulator uses 8-bit result handling.

Examples:

- 255 + 1 = 0 (Overflow)
- 0 - 1 = 255 (Underflow)

## Instruction Execution

The simulator supports two execution modes:

1. **Execute Instruction:** Executes all the clock steps required to complete an instruction.
2. **Next Clock Step:** Executes one micro-operation at a time.

For example, an ADD instruction follows three stages:

1. FETCH_A – Transfers Source A to temporary register A.
2. FETCH_B – Transfers Source B to temporary register B.
3. ALU – Performs addition and stores the result in the destination register.

Each micro-operation increments the clock counter and is recorded in the execution history.

##  Running Unit Tests

The project includes automated tests for CPU operations and simulator functionality.

Run the test suite using:

```bash
python -m unittest -v test_simulator.py
```

The tests cover:

- Register transfer
- Arithmetic operations
- Logical operations
- Increment and decrement
- Bit shifting
- Register clearing
- Overflow and underflow
- Invalid input handling
- Clock-cycle verification
- Common bus functionality
- Step-by-step execution
- Reset functionality

##  Learning Objectives

This project demonstrates practical concepts of Computer Organization and Architecture:

- Register Organisation
- Register Transfer Language (RTL)
- Common Bus System
- Arithmetic Logic Unit (ALU)
- Micro-operations
- Instruction Execution
- Clock Cycles
- 8-bit CPU Datapath

##  Project Information

**Project Name:** CPU Register Organisation & RTL Simulator

**Programming Language:** Python

**GUI Framework:** Tkinter

**Architecture:** 8-bit CPU

**Testing Framework:** Python unittest
