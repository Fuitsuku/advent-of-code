def parse_input():
    with open('input.txt') as file:
        lines = file.read().splitlines()

    return lines

def main():
    input = parse_input()

if __name__ == "__main__":
    main()