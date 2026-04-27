# import time

# FILE_NAME = "inputs.txt"

# def parse_input(file_name):
#     with open(file_name, "r") as file:
#         lines = file.readlines()

#     for i in range(len(lines)): # Thanks Soeren
#         lines[i] = lines[i].split("\n")[0]

#     return lines

# def find_max_joltage(battery_row, length):
#     final_joltage = ""
#     remaining_length = length
#     remaining_battery_row = battery_row

#     while remaining_length >= 0:
#         local_battery_row = remaining_battery_row[:len(remaining_battery_row) - remaining_length]
#         max_value = 0
#         max_value_index = -1

#         for i in range(len(local_battery_row)):
#             local_value = int(local_battery_row[i])
#             if local_value > max_value:
#                 max_value = local_value
#                 max_value_index = i

#         final_joltage += str(max_value)
#         remaining_battery_row = remaining_battery_row[max_value_index+1:]
#         remaining_length -= 1
    
#     return int(final_joltage)


# def main():
#     start = time.time()
#     # battery_rows = ["7657222591427217122445272425253565561122226426262235211484443362522725526264152632322121122211226432"]
#     battery_rows = parse_input(FILE_NAME)
#     total_joltage = 0
    
#     for battery_row in battery_rows:
#         total_joltage += find_max_joltage(battery_row, 11)
    
#     stop = time.time()
#     print(f"{stop - start}")
#     return total_joltage

# if __name__ == "__main__" :
#     print(main())

import time

def parse_input():
    with open("input.txt") as file:
        lines = file.read().splitlines()

    return lines

def find_joltage(battery, current_cell, turn, joltage=""):
    if turn < 0:
        return joltage

    largest_cell = (0, 0)
    for index in range(current_cell[0]+1, len(battery)-turn):
        cell = int(battery[index])
        if cell > largest_cell[1]:
            largest_cell = (index, cell)
            current_cell = largest_cell

    joltage = joltage + str(largest_cell[1])
    return find_joltage(battery, current_cell, turn-1, joltage)

def main(battery_input):
    start = time.time()
    total_joltage = 0
    for battery in battery_input:
        joltage = find_joltage(battery, (-1, 0), 11)
        total_joltage += int(joltage)


    stop = time.time()

    print(f"{stop - start}")
    return total_joltage

if __name__ == '__main__':
    input_battery = parse_input()
    print(main(input_battery))
