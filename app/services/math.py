from abc import ABC, abstractmethod

class Operation(ABC):
    def __init__(self, number: int):
        self.number = number

    @abstractmethod
    def compute(self) -> int:
        pass


class PowOperation:
    def __init__(self, base: int, exponent: int):
        self.base = base
        self.exponent = exponent

    def compute(self) -> int:
        return self.base ** self.exponent


class FactorialOperation(Operation):
    def compute(self) -> int:
        result = 1
        for i in range(2, self.number + 1):
            result *= i
        return result


class FibonacciOperation(Operation):
    def compute(self) -> int:
        a, b = 0, 1
        for _ in range(self.number):
            a, b = b, a + b
        return a
