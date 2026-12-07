class CPU:

    BINARY_OPS = ("ADD", "SUB", "AND", "OR", "XOR")
    UNARY_OPS = ("NOT", "INC", "DEC", "SHL", "SHR")
    OPERATIONS = ("MOV", "CLR") + BINARY_OPS + UNARY_OPS

    def __init__(self):
        self.reset()

    # Initialize all CPU components
    def reset(self):
        self.registers = {
            "R0": 0,
            "R1": 0,
            "R2": 0,
            "R3": 0
        }

        self.bus = None
        self.temp_a = 0
        self.temp_b = 0
        self.clock = 0
        self.history = []
        self.pending = []
        self.active_source = None
        self.active_destination = None
        self.last_operation = "IDLE"

    # Convert decimal value to 8-bit binary
    def binary(self, value):
        return format(value & 255, "08b")

    # Validate register name
    def validate_register(self, register):
        if register not in self.registers:
            raise ValueError("Invalid register name")

    # Record each clock cycle
    def record(self, message):
        self.clock += 1
        log = f"T{self.clock}: {message}"
        self.history.append(log)
        return log

    # Load a value into a register through the bus
    def load(self, register, value):
        if self.pending:
            raise ValueError("Complete the current instruction first")

        self.validate_register(register)

        if not isinstance(value, int) or not 0 <= value <= 255:
            raise ValueError("Enter an integer between 0 and 255")

        self.bus = value
        self.registers[register] = self.bus
        self.active_source = "INPUT"
        self.active_destination = register
        self.last_operation = "LOAD"

        return self.record(
            f"INPUT -> BUS -> {register} | Value = {value}"
        )

    # Arithmetic Logic Unit
    def alu(self, operation, a, b=0):

        if operation == "ADD":
            result = a + b

        elif operation == "SUB":
            result = a - b

        elif operation == "AND":
            result = a & b

        elif operation == "OR":
            result = a | b

        elif operation == "XOR":
            result = a ^ b

        elif operation == "NOT":
            result = ~a

        elif operation == "INC":
            result = a + 1

        elif operation == "DEC":
            result = a - 1

        elif operation == "SHL":
            result = a << 1

        elif operation == "SHR":
            result = a >> 1

        else:
            raise ValueError("Invalid ALU operation")

        # Restrict result to 8 bits
        return result & 255

    # Prepare instruction for clock-step execution
    def prepare(self, operation, destination,
                source_a="R0", source_b="R1"):

        if self.pending:
            raise ValueError("An instruction is already running")

        operation = operation.upper()

        if operation not in self.OPERATIONS:
            raise ValueError("Invalid operation")

        self.validate_register(destination)

        if operation != "CLR":
            self.validate_register(source_a)

        if operation in self.BINARY_OPS:
            self.validate_register(source_b)

        self.last_operation = operation

        if operation == "MOV":
            self.pending = [
                ("TRANSFER", source_a, destination)
            ]

        elif operation == "CLR":
            self.pending = [
                ("CLEAR", destination)
            ]

        elif operation in self.BINARY_OPS:
            self.pending = [
                ("FETCH_A", source_a),
                ("FETCH_B", source_b),
                ("ALU", operation, destination)
            ]

        else:
            self.pending = [
                ("FETCH_A", source_a),
                ("ALU", operation, destination)
            ]

    # Execute one clock cycle
    def step(self):

        if not self.pending:
            return None

        instruction = self.pending.pop(0)
        action = instruction[0]

        if action == "FETCH_A":
            source = instruction[1]
            self.bus = self.registers[source]
            self.temp_a = self.bus

            self.active_source = source
            self.active_destination = "A"

            message = f"{source} -> BUS -> A | Value = {self.bus}"

        elif action == "FETCH_B":
            source = instruction[1]
            self.bus = self.registers[source]
            self.temp_b = self.bus

            self.active_source = source
            self.active_destination = "B"

            message = f"{source} -> BUS -> B | Value = {self.bus}"

        elif action == "TRANSFER":
            source = instruction[1]
            destination = instruction[2]

            self.bus = self.registers[source]
            self.registers[destination] = self.bus

            self.active_source = source
            self.active_destination = destination

            message = (
                f"{source} -> BUS -> {destination}"
                f" | Value = {self.bus}"
            )

        elif action == "CLEAR":
            destination = instruction[1]

            self.bus = 0
            self.registers[destination] = 0

            self.active_source = "ZERO"
            self.active_destination = destination

            message = f"ZERO -> BUS -> {destination}"

        elif action == "ALU":
            operation = instruction[1]
            destination = instruction[2]

            self.bus = self.alu(
                operation, self.temp_a, self.temp_b
            )

            self.registers[destination] = self.bus

            self.active_source = "ALU"
            self.active_destination = destination

            message = (
                f"ALU ({operation}) -> BUS -> {destination}"
                f" | Result = {self.bus}"
            )

        return self.record(message)

    # Execute a complete instruction
    def execute(self, operation, destination,
                source_a="R0", source_b="R1"):

        self.prepare(
            operation, destination, source_a, source_b
        )

        while self.pending:
            self.step()

        return self.registers[destination]


# Temporary demonstration
if __name__ == "__main__":

    cpu = CPU()

    cpu.load("R0", 10)
    cpu.load("R1", 20)

    cpu.execute("ADD", "R2", "R0", "R1")

    print("REGISTER BANK")
    print("-----------------------------")

    for register, value in cpu.registers.items():
        print(register, "=", value, "|", cpu.binary(value))

    print("\nEXECUTION HISTORY")
    print("-----------------------------")

    for log in cpu.history:
        print(log)

    print("\nTotal Clock Cycles:", cpu.clock)