import unittest
from cpu import CPU


class TestSimulator(unittest.TestCase):

    # Initialize CPU before every test
    def setUp(self):
        self.cpu = CPU()
        self.cpu.load("R0", 12)
        self.cpu.load("R1", 10)

    # 1. Register transfer
    def test_transfer(self):
        result = self.cpu.execute("MOV", "R2", "R0")
        self.assertEqual(result, 12)

    # 2. Addition
    def test_addition(self):
        result = self.cpu.execute("ADD", "R2", "R0", "R1")
        self.assertEqual(result, 22)

    # 3. Subtraction
    def test_subtraction(self):
        result = self.cpu.execute("SUB", "R2", "R0", "R1")
        self.assertEqual(result, 2)

    # 4. Logical AND
    def test_and(self):
        result = self.cpu.execute("AND", "R2", "R0", "R1")
        self.assertEqual(result, 8)

    # 5. Logical OR
    def test_or(self):
        result = self.cpu.execute("OR", "R2", "R0", "R1")
        self.assertEqual(result, 14)

    # 6. Logical XOR
    def test_xor(self):
        result = self.cpu.execute("XOR", "R2", "R0", "R1")
        self.assertEqual(result, 6)

    # 7. Logical NOT
    def test_not(self):
        result = self.cpu.execute("NOT", "R2", "R0")
        self.assertEqual(result, 243)

    # 8. Increment
    def test_increment(self):
        result = self.cpu.execute("INC", "R2", "R0")
        self.assertEqual(result, 13)

    # 9. Decrement
    def test_decrement(self):
        result = self.cpu.execute("DEC", "R2", "R0")
        self.assertEqual(result, 11)

    # 10. Left shift
    def test_left_shift(self):
        result = self.cpu.execute("SHL", "R2", "R0")
        self.assertEqual(result, 24)

    # 11. Right shift
    def test_right_shift(self):
        result = self.cpu.execute("SHR", "R2", "R0")
        self.assertEqual(result, 6)

    # 12. Clear register
    def test_clear(self):
        result = self.cpu.execute("CLR", "R0")
        self.assertEqual(result, 0)

    # 13. Overflow handling
    def test_overflow(self):
        self.cpu.load("R0", 255)
        self.cpu.load("R1", 1)

        result = self.cpu.execute("ADD", "R2", "R0", "R1")
        self.assertEqual(result, 0)

    # 14. Underflow handling
    def test_underflow(self):
        self.cpu.load("R0", 0)

        result = self.cpu.execute("DEC", "R2", "R0")
        self.assertEqual(result, 255)

    # 15. Invalid input
    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            self.cpu.load("R0", 300)

    # 16. Negative input
    def test_negative_input(self):
        with self.assertRaises(ValueError):
            self.cpu.load("R0", -10)

    # 17. Invalid register
    def test_invalid_register(self):
        with self.assertRaises(ValueError):
            self.cpu.load("R5", 10)

    # 18. Clock cycle verification
    def test_clock_cycles(self):
        initial_clock = self.cpu.clock

        self.cpu.execute("ADD", "R2", "R0", "R1")

        self.assertEqual(
            self.cpu.clock - initial_clock, 3
        )

    # 19. Common bus verification
    def test_common_bus(self):
        self.cpu.execute("MOV", "R2", "R0")
        self.assertEqual(self.cpu.bus, 12)

    # 20. Step-by-step execution
    def test_step_execution(self):
        self.cpu.prepare("ADD", "R2", "R0", "R1")

        self.cpu.step()
        self.assertEqual(self.cpu.temp_a, 12)
        self.assertEqual(self.cpu.bus, 12)
        self.assertEqual(self.cpu.registers["R2"], 0)

        self.cpu.step()
        self.assertEqual(self.cpu.temp_b, 10)
        self.assertEqual(self.cpu.bus, 10)
        self.assertEqual(self.cpu.registers["R2"], 0)

        self.cpu.step()
        self.assertEqual(self.cpu.registers["R2"], 22)
        self.assertEqual(self.cpu.bus, 22)
        self.assertFalse(self.cpu.pending)

    # 21. Reset functionality
    def test_reset(self):
        self.cpu.reset()

        self.assertEqual(
            self.cpu.registers,
            {"R0": 0, "R1": 0, "R2": 0, "R3": 0}
        )

        self.assertEqual(self.cpu.clock, 0)
        self.assertIsNone(self.cpu.bus)
        self.assertEqual(self.cpu.history, [])
        self.assertEqual(self.cpu.pending, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)