FILE_NAME = "inputs.txt"

def parse_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()

    for i in range(len(lines)): # Thanks Soeren
        lines[i] = lines[i].split("\n")[0]

    return lines

def find_max_joltage(battery_row):
    l = 0
    max_joltage = 0

    for r in range(1, len(battery_row)):
        left_value = battery_row[l]
        right_value = battery_row[r]
        local_joltage = int(f"{left_value}{right_value}")

        if local_joltage > max_joltage:
            max_joltage = local_joltage

        if right_value > left_value:
            l = r
    
    return max_joltage

def main():
    battery_rows = parse_input(FILE_NAME)
    total_joltage = 0
    
    for battery_row in battery_rows:
        total_joltage += find_max_joltage(battery_row)
    
    return total_joltage

if __name__ == "__main__" :
    print(main())