"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 1 - Python Fundamentals, Strings & Tuples
Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite
"""


def get_positive_int(prompt: str) -> int:
    """Read and validate a positive integer using explicit type casting."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if value <= 0:
                print("  [!] Please enter a positive integer (> 0).")
                continue
            return value
        except ValueError:
            print("  [!] Invalid input. Enter digits only.")
            continue


def prime_check_and_factors(n: int) -> None:
    """Check whether n is prime and display its prime factorization."""
    if n == 1:
        print("  1 is neither prime nor composite. Prime factors: []")
        return

    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break

    factors = []
    temp = n
    divisor = 2
    while divisor * divisor <= temp:
        while temp % divisor == 0:
            factors.append(divisor)
            temp //= divisor
        divisor += 1
    if temp > 1:
        factors.append(temp)

    status = "Prime" if is_prime else "Composite"
    print(f"  Number       : {n}")
    print(f"  Status       : {status}")
    print(f"  Prime Factors: {' × '.join(str(f) for f in factors)}")


def armstrong_and_palindrome(n: int) -> None:
    """Verify whether n is an Armstrong number and/or a Palindrome."""
    digits = str(n)
    power = len(digits)
    armstrong_sum = sum(int(d) ** power for d in digits)
    is_armstrong = armstrong_sum == n

    temp = n
    reversed_num = 0
    while temp > 0:
        reversed_num = reversed_num * 10 + (temp % 10)
        temp //= 10
    is_palindrome = reversed_num == n

    print(f"  Number          : {n}")
    print(f"  Armstrong Check : {'Yes' if is_armstrong else 'No'} (digit power sum = {armstrong_sum})")
    print(f"  Palindrome Check: {'Yes' if is_palindrome else 'No'} (reversed = {reversed_num})")


def gcd_and_lcm(a: int, b: int) -> None:
    """Compute GCD and LCM using arithmetic operators (Euclidean algorithm)."""
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    gcd_val = x
    lcm_val = (a * b) // gcd_val
    print(f"  Inputs: a = {a}, b = {b}")
    print(f"  GCD   : {gcd_val}")
    print(f"  LCM   : {lcm_val}")


def numeric_pyramid(rows: int) -> None:
    """Print a centered numeric pyramid using nested for loops."""
    print(f"\n  Numeric Pyramid ({rows} rows):")
    for i in range(1, rows + 1):
        spaces = "  " * (rows - i)
        asc = " ".join(str(j) for j in range(1, i + 1))
        desc = " ".join(str(j) for j in range(i - 1, 0, -1))
        line = f"{asc} {desc}".strip()
        print(f"  {spaces}{line}")


def future_feature_placeholder() -> None:
    """Reserved placeholder for upcoming number-theory module."""
    pass


def main() -> None:
    print("=" * 55)
    print("   UNIT 1.1: NUMBER THEORY & PATTERN SUITE")
    print("=" * 55)

    while True:
        print("\nMenu Options:")
        print("  1. Prime Check & Prime Factors")
        print("  2. Armstrong & Palindrome Verification")
        print("  3. GCD & LCM Calculation")
        print("  4. Numeric Pyramid Pattern")
        print("  5. Future Option (Coming Soon)")
        print("  6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice not in {"1", "2", "3", "4", "5", "6"}:
            print("  [!] Invalid menu choice. Please select between 1 and 6.")
            continue

        if choice == "1":
            num = get_positive_int("Enter a positive integer: ")
            prime_check_and_factors(num)
        elif choice == "2":
            num = get_positive_int("Enter a positive integer: ")
            armstrong_and_palindrome(num)
        elif choice == "3":
            a = get_positive_int("Enter first positive integer : ")
            b = get_positive_int("Enter second positive integer: ")
            gcd_and_lcm(a, b)
        elif choice == "4":
            rows = get_positive_int("Enter number of rows (1-9): ")
            numeric_pyramid(min(rows, 9))
        elif choice == "5":
            future_feature_placeholder()
            print("  [i] Feature 5 is reserved as a placeholder (pass) for a future update.")
        elif choice == "6":
            print("Exiting Number Theory Suite. Goodbye!")
            break


if __name__ == "__main__":
    main()
