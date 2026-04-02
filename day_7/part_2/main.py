def parse_input():
    with open('input.txt') as file:
        lines = file.read().splitlines()

    return lines[0], lines[::2]


def find_staring_beam(manifold):
    for i, particle in enumerate(manifold):
        if particle == "S":
            return {i : 1}

    return None


def count_permutations(manifold, beams):
    num_permutations = 1
    for row in manifold:
        new_beams = {}
        for beam in beams:
            if row[beam] == "^":
                if beam+1 in new_beams:
                    new_beams[beam+1] += beams[beam]
                else:
                    new_beams[beam+1] = beams[beam]
                if beam-1 in new_beams:
                    new_beams[beam-1] += beams[beam]
                else:
                    new_beams[beam-1] = beams[beam]
                num_permutations += beams[beam]
            else:
                if beam in new_beams:
                    new_beams[beam] += beams[beam]
                else:
                    new_beams[beam] = beams[beam]
        beams = new_beams

    return num_permutations

def main():
    starting_manifold, manifold = parse_input()
    manifold = manifold[1:]
    beams = find_staring_beam(starting_manifold)
    num_permutations = count_permutations(manifold, beams)

    print(num_permutations)


if __name__ == '__main__':
    # input = [".......S.......","...............",".......^.......","...............","......^.^......","...............",".....^.^.^.....","...............","....^.^...^....","...............","...^.^...^.^...","...............","..^...^.....^..","...............",".^.^.^.^.^...^.","..............."]
    # starting_manifold, manifold = input[0], input[::2]
    # manifold = manifold[1:]

    # beams = find_staring_beam(starting_manifold)
    # num_permutations = count_permutations(manifold, beams)
    # print(num_permutations)
    main()