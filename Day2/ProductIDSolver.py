import sys

## read the file, can be separated line, wrapped, or not 
def read_file(file_path):
    """Read a file and return the contents as a string."""
    with open(file_path, 'r') as file:
        return file.read().strip()

##parse the output from the read file 
def parse_ranges(file_content):
    """
    Parse the input line into a list of (start, end) tuples.
    Format: "11-22,95-115,998-1012,..."
    """
    ranges = []
    for range_str in file_content.split(','):
        if not range_str.strip():
            continue
        start, end = map(int, range_str.split('-'))
        ranges.append((start, end))
    return ranges

##check for invalid id from a specific product id
def is_invalid_id_doubles(product_id):
    """
    Check if a product ID is invalid.
    An invalid ID is made of some sequence of digits repeated twice.
    Examples: 55 (5 twice), 6464 (64 twice), 123123 (123 twice)
    """
    id_str = str(product_id)
    length = len(id_str)
    
    # Must have even length to be split into two equal halves
    if length % 2 != 0:
        return False
    
    # Split into two halves and check if they're equal
    half_length = length // 2
    first_half = id_str[:half_length]
    second_half = id_str[half_length:]
    
    return first_half == second_half


def is_invalid_id(product_id):
    """
    Check if a product ID is invalid.
    An invalid ID is made of some sequence of digits all the same.
    Examples: 555555 (5 five times), 646464 (64 six times), 123123123 (123 three times)
    """
    id_str = str(product_id)
    length = len(id_str)

    #Any pattern repeates 2 or more times now 
    #Pattern length can be 1 (single digit) up to length//2
    #We check all possible pattern lengths from 1 to length//2
    for pattern_length in range(1, length // 2 + 1):
        #pattern length divides equally  otherwise we return false  
        if length % pattern_length != 0:
            continue
        
        num_reps = length // pattern_length

        pattern = id_str[:pattern_length]

        if pattern * num_reps == id_str:
            return True
    return False



def find_invalid_ids_in_range(start, end):
    """Find all invalid IDs in a given range [start, end]."""
    invalid_ids = []
    for product_id in range(start, end + 1):
        if is_invalid_id(product_id):
            invalid_ids.append(product_id)
    return invalid_ids


def solve_product_ids(ranges):
    """
    Main solving function.
    Parse ranges, find all invalid IDs, and return their sum.
    """
    all_invalid_ids = []
    
    for start, end in ranges:
        invalid_ids = find_invalid_ids_in_range(start, end)
        all_invalid_ids.extend(invalid_ids)    
    total_sum = sum(all_invalid_ids)
    return total_sum


def main():
    """Main entry point for command line usage."""
    if len(sys.argv) != 2:
        print("Usage: python ProductIDSolver.py <input_file>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    file_content = read_file(file_path)
    ranges = parse_ranges(file_content)
    total_sum = solve_product_ids(ranges)
    print(f"\nTotal sum of all invalid IDs: {total_sum}")
    return total_sum


if __name__ == "__main__":
    main()

