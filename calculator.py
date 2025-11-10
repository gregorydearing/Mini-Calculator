"""Mini Calculator

A simple Python CLI calculator that supports +, -, *, /, and ~ (for quotient & remainder).
"""

def calculate(text_input):
    """Performs a basic arithmetic operation based on the user's input string."""
    if '+' in text_input:
        parts = text_input.split('+')
        return int(parts[0]) + int(parts[1])
    elif '-' in text_input:
        parts = text_input.split('-')
        return int(parts[0]) - int(parts[1])
    elif '*' in text_input:
        parts = text_input.split('*')
        return int(parts[0]) * int(parts[1])
    elif '/' in text_input:
        parts = text_input.split('/')
        return int(parts[0]) / int(parts[1])
    elif '~' in text_input:
        parts = text_input.split('~')
        a = int(parts[0])
        b = int(parts[1])
        quotient = a // b
        remainder = a % b
        return quotient, remainder

def main():
    """Runs the calculator CLI loop."""
    print("Welcome to the Python calculator!")
    num_calculations = int(input("How many calculations do you want to do? "))

    for _ in range(num_calculations):
        user_input = input("What do you want to calculate? ")
        result = calculate(user_input)
        if isinstance(result, tuple):
            q, r = result
            print(f"The answer is {q}. The remainder is {r}.")
        else:
            print(f"The answer is {result}")

if __name__ == "__main__":
    main()
