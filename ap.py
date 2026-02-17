def greet():
    return "Hello! Welcome to GitHub."


def add_numbers(a, d):
    return a + d


def main():
    print(greet())
    
    result = add_numbers(5, 10)
    print(f"Addition Result: {result}")


if __name__ == "__main__":
    main()
