import time

FILE_NAME = "input.txt"

def parse_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()

    for i in range(len(lines)): # Thanks Soeren
        lines[i] = lines[i].split("\n")[0]

    return lines

def find_adjacent(pair, max_dimensions):
    adjacent_pairs = []
    for x in range(pair[0] - 1, pair[0]+2): #range is not iNcLuSiVE
        for y in range(pair[1] - 1, pair[1] + 2):
            if  ((x,y) == pair):
                continue
            if (0 > x or x > max_dimensions[0]):
                continue
            if (0 > y or y > max_dimensions[1]):
                continue

            adjacent_pairs.append((x,y))
    
    print(adjacent_pairs)
    return adjacent_pairs

def count_adjacent(pairs, paper_stacks): # pair = (1, 1)
    num_rolls = 0

    for pair in pairs:
        x = pair[0]
        y = pair[1]
        if paper_stacks[x][y] == "@":
            num_rolls += 1
    
    if num_rolls < 4:
        return 1
    else:
        return 0

def main():
    start = time.time()
    paper_stacks = parse_input(FILE_NAME)
    total_rolls = 0
    
    for x in range(len(paper_stacks[0])):
        for y in range(len(paper_stacks)):
            total_rolls += count_adjacent((x,y), )
    
    stop = time.time()
    print(f"{stop - start}")
    return total_rolls

if __name__ == "__main__" :
    # find_adjacent((0,2), (10, 10))
    print(main())