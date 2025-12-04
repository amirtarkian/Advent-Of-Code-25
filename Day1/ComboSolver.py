

import sys
from time import daylight



#Read of a file and return the contents as a list of strings, where each string is a full line from the file
def read_file(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

#where f is a list of strings each string is a full line from the file so f looks like (("L10"),("R150"),("L550"),("R137"))
def solve_combo(f): 
    dial = 50
    num_zeros = 0
    for line in f:
        direction = line[0]
        amount = int(line[1:])
        if direction == "L":
            if dial == 0:
                num_zeros += amount // 100
            elif amount >= dial:
                num_zeros += (amount - dial) // 100 + 1
            dial = (dial - amount) % 100
        elif direction == "R":
            num_zeros += (dial + amount) // 100
            dial = (dial + amount) % 100
    return num_zeros    

##I can call this from the command line like this: python ComboSolver.py "Day1/combo.txt"
def main():
    if len(sys.argv) != 2:
        sys.exit(1)
    file_path = sys.argv[1]
    f = read_file(file_path)
    solved_combo = solve_combo(f)
    print(f"The solved combo is: {solved_combo}")
    return solved_combo

if __name__ == "__main__":
    main()












