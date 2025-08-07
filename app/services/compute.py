from app.services.math import PowOperation, FactorialOperation, FibonacciOperation
from app.services.executor import run_in_thread

# selecteaza si executa operatia aleasa pe cate un thread separat
def calculate_math(operation_name: str, number: int, exponent: int = None) -> int:
    if operation_name == "pow":
        if exponent is None:
            raise ValueError("Missing exponent for pow operation")
        operation = PowOperation(number, exponent)
    elif operation_name == "factorial":
        operation = FactorialOperation(number)
    elif operation_name == "fibonacci":
        operation = FibonacciOperation(number)
    else:
        raise ValueError(f"Unsupported operation: {operation_name}")

    future = run_in_thread(operation.compute)
    return future.result()
