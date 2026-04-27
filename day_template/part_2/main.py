TESTING = True

def parse_input():
    with open('input.txt') as file:
        lines = file.read().splitlines()

    return lines

def calculate(input):
    pass

def main():
    input = parse_input()
    result = calculate(input)

    return result

if __name__ == "__main__":
    if TESTING:
        test_input = [""]
        result = calculate(test_input)
        print(result)
    else:
        print(main())