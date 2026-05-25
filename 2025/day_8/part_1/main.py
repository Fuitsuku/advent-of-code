TESTING = False

class DistancePair:
    def __init__(self, jb1, jb2, distance):
        self.jb1 = jb1
        self.jb2 = jb2
        self.distance = distance 

    def __str__(self):
        return f"Distance {self.distance:.2f} between {self.jb1} and {self.jb2}"

class Circuit:
    def __init__(self):
        self.elements = set()
    
    def insert_jb(self, jb):
        self.elements.add(jb)
    
    def __str__(self):
        return f"{self.elements}"

class JunctionBox:
    def __init__(self, location, circuit):
        self.location = location
        self.circuit = circuit

def parse_input():
    with open('input.txt') as file:
        lines = file.read().splitlines()

    return lines

def calculate_euclidean_distance(jb1, jb2):
    intermediate = ((jb1.location[0]-jb2.location[0]) ** 2) + ((jb1.location[1]-jb2.location[1]) ** 2) + ((jb1.location[2]-jb2.location[2]) ** 2) 
    distance = intermediate ** (1/2)

    return distance

def solve(input):
    result = 1
    distance_pairs = []
    junction_boxes = []

    for coordinates in input:
        circuit = Circuit()
        jb = JunctionBox(coordinates, circuit)
        circuit.insert_jb(jb)
        junction_boxes.append(jb)

    for i in range(len(junction_boxes)):
        for j in range(i + 1, len(junction_boxes)):
            jb1, jb2 = junction_boxes[i], junction_boxes[j]
            distance = calculate_euclidean_distance(jb1, jb2)
            distance_pairs.append(DistancePair(jb1, jb2, distance))

    sorted_distances = sorted(distance_pairs, key=lambda pair: pair.distance)

    index = 0
    for i in range(1000):
        distance_pair = sorted_distances[index]
        jb1 = distance_pair.jb1
        jb2 = distance_pair.jb2

        # # We don't want to count connections between two jbs that already sit in the same circuit. So we keep skipping forward in index until the two connections are in separate circuits.
        # while jb2 in jb1.circuit.elements:
        #     index += 1
        #     distance_pair = sorted_distances[index]
        #     jb1 = distance_pair.jb1
        #     jb2 = distance_pair.jb2
        
        # We replace both since both jbs could be either jb1 or jb2 across the different DistancePairs. In the while loop, we only check if jb2 is in jb1's circuit, so we have to make sure the comparison is valid in either direction.
        # We also need to keep all jbs in a circuit in sync because any connections with any of the jbs should update all instances of the circuit
        jb1.circuit.elements |= jb2.circuit.elements
        for jb in jb1.circuit.elements:
            jb.circuit = jb1.circuit
        index += 1

    # Find the largest three circuits
    circuits = set()
    for jb in junction_boxes:
        circuits.add(jb.circuit)
    circuits_array = list(circuits)
    circuits_sorted = sorted(circuits_array, key=lambda circuit: len(circuit.elements), reverse=True)
    
    circuit_lengths = [len(list(circuit.elements)) for circuit in circuits_sorted[0:3]]

    for length in circuit_lengths:
        result *= length

    return result

def main():
    input = parse_input()
    input = [[int(x) for x in coordinates_string.split(",")] for coordinates_string in input]
    result = solve(input)

    return result

if __name__ == "__main__":
    if TESTING:
        test_input = ["162,817,812","57,618,57","906,360,560","592,479,940","352,342,300","466,668,158","542,29,236","431,825,988","739,650,466","52,470,668","216,146,977","819,987,18","117,168,530","805,96,715","346,949,466","970,615,88","941,993,340","862,61,35", "984,92,344","425,690,689"]
        test_input = [[int(x) for x in coordinates_string.split(",")] for coordinates_string in test_input]
        result = solve(test_input)
        print(result)
    
    else:
        print(main())