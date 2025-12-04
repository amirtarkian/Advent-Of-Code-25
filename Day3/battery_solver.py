import sys 

## read the file  and return the contents as strings in a list where each entry in the list is a full line from the file 
def read_file(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

#make the largest possible k digit number you can from a large number of n digits by picking k digits from the number where the left most digit has to be of a higher order than the right most digit. 
def find_largest_k_number(number, k):
    result = 0
    start_idx = 0
    for i in range(k):
        end_idx = len(number) - k + i
        max_digit = -1
        max_pos = start_idx
        for j in range(start_idx, end_idx + 1):
            if int(number[j]) > max_digit:
                max_digit = int(number[j])
                max_pos = j
        result = result * 10 + max_digit
        start_idx = max_pos + 1
    # print(f"Largest number for number {number} is {result}")
    return result

def get_total(numbers, k):
    total_sum = 0
    for number in numbers:
        total_sum += find_largest_k_number(number, k)
    return total_sum


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python battery_solver.py <input_file> <num_digits>")
        sys.exit(1)
    file_path = sys.argv[1]
    num_digits = int(sys.argv[2])
    numbers = read_file(file_path)
    total = get_total(numbers, num_digits)
    print(f"The total is: {total}")  