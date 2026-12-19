"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 2 - Python Collections, Modules & Functions
Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger
"""

import math
from datetime import datetime


class NegativeSqrtError(Exception):
    """Custom exception raised when attempting square root of a negative number."""


class NonPositiveLogError(Exception):
    """Custom exception raised when attempting logarithm of a non-positive number."""


def safe_arithmetic(op: str, a: float, b: float) -> float:
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ZeroDivisionError("Division by zero is undefined.")
        return a / b
    raise ValueError(f"Unsupported arithmetic operator: {op}")


def safe_power(base: float, exp: float) -> float:
    return math.pow(base, exp)


def safe_sqrt(x: float) -> float:
    if x < 0:
        raise NegativeSqrtError(f"Cannot compute real square root of negative number ({x}).")
    return math.sqrt(x)


def safe_log10(x: float) -> float:
    if x <= 0:
        raise NonPositiveLogError(f"Logarithm is undefined for non-positive number ({x}).")
    return math.log10(x)


def safe_trig(func_name: str, degrees: float) -> float:
    rad = math.radians(degrees)
    if func_name == "sin":
        return math.sin(rad)
    if func_name == "cos":
        return math.cos(rad)
    if func_name == "tan":
        if math.isclose(math.cos(rad), 0.0, abs_tol=1e-12):
            raise ZeroDivisionError(f"tan({degrees}°) is undefined.")
        return math.tan(rad)
    raise ValueError(f"Unknown trigonometric function: {func_name}")


def main() -> None:
    history = []
    attempt_count = 0

    print("=" * 62)
    print("     UNIT 2.3: FAULT-TOLERANT SCIENTIFIC CALCULATOR")
    print("=" * 62)

    while True:
        print("\nOperations:")
        print("  1. Arithmetic (+, -, *, /)")
        print("  2. Power (base ^ exponent)")
        print("  3. Square Root")
        print("  4. Logarithm (base 10)")
        print("  5. Trigonometry (sin / cos / tan in degrees)")
        print("  6. View Calculation History")
        print("  7. Exit")

        choice = input("\nSelect an option (1-7): ").strip()
        if choice == "7":
            print("Exiting Scientific Calculator. Goodbye!")
            break
        if choice == "6":
            print("\n--- Valid Calculation History ---")
            if not history:
                print("  No valid calculations logged yet.")
            else:
                for idx, entry in enumerate(history, start=1):
                    print(f"  {idx}. [{entry['timestamp']}] {entry['expression']} = {entry['result']:.6g}")
            continue
        if choice not in {"1", "2", "3", "4", "5"}:
            print("  [!] Invalid menu selection.")
            continue

        attempt_count += 1
        status = "FAILED"
        expression = ""
        result = None

        try:
            if choice == "1":
                op = input("  Operator (+, -, *, /): ").strip()
                a = float(input("  First number : ").strip())
                b = float(input("  Second number: ").strip())
                expression = f"{a} {op} {b}"
                result = safe_arithmetic(op, a, b)
            elif choice == "2":
                base = float(input("  Base    : ").strip())
                exp = float(input("  Exponent: ").strip())
                expression = f"{base} ^ {exp}"
                result = safe_power(base, exp)
            elif choice == "3":
                x = float(input("  Number: ").strip())
                expression = f"sqrt({x})"
                result = safe_sqrt(x)
            elif choice == "4":
                x = float(input("  Number: ").strip())
                expression = f"log10({x})"
                result = safe_log10(x)
            elif choice == "5":
                fn = input("  Function (sin/cos/tan): ").strip().lower()
                deg = float(input("  Angle in degrees: ").strip())
                expression = f"{fn}({deg}°)"
                result = safe_trig(fn, deg)
        except ValueError as err:
            print(f"  [ValueError] {err}")
        except ZeroDivisionError as err:
            print(f"  [ZeroDivisionError] {err}")
        except OverflowError as err:
            print(f"  [OverflowError] Result exceeded floating-point limits: {err}")
        except (NegativeSqrtError, NonPositiveLogError) as err:
            print(f"  [{type(err).__name__}] {err}")
        else:
            status = "SUCCESS"
            print(f"  Result: {expression} = {result:.6g}")
            history.append({
                "timestamp": datetime.now().strftime("%H:%M:%S"),
                "expression": expression,
                "result": result,
            })
        finally:
            print(f"  [Audit #{attempt_count}] Status: {status} | Valid Logs Stored: {len(history)}")


if __name__ == "__main__":
    main()
