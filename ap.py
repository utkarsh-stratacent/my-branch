def greet():
    return "Hello! Welcome to GitHub."


def add_numbers(a, c):
    return a + c


def main():
    print(greet())
    
    result = add_numbers(5, 10)
    print(f"Addition Result: {result}")


if __name__ == "__main__":
    main()
