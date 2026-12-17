"""Simple command-line calculator."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a, b):
    return a ** b


def modulo(a, b):
    if b == 0:
        raise ValueError("Cannot take modulo by zero")
    return a % b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "^": power,
    "%": modulo,
}


def main():
    print("Simple Calculator (type 'q' to quit)")
    while True:
        op = input("Operation (+, -, *, /, ^, %): ").strip()
        if op.lower() == "q":
            break
        if op not in OPERATIONS:
            print("Unknown operation, try again.")
            continue
        try:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            print("Result:", OPERATIONS[op](a, b))
        except ValueError as err:
            print("Error:", err)


if __name__ == "__main__":
    main()
