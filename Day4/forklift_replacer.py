import sys

def read_file(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

def count_adjacent(matrix, i, j):
    """Count the number of @ symbols in the 8 adjacent positions"""
    count = 0
    m = len(matrix)
    n = len(matrix[0]) if m > 0 else 0
    
    # Check all 8 directions
    for di in [-1, 0, 1]:
        for dj in [-1, 0, 1]:
            if di == 0 and dj == 0:
                continue  # Skip the cell itself
            ni, nj = i + di, j + dj
            if 0 <= ni < m and 0 <= nj < n:
                if matrix[ni][nj] == '@':
                    count += 1
    return count

def find_matching_indices(matrix):
    """Find all indices where @ has fewer than 4 adjacent @ symbols"""
    indices = []
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] == '@':
                if count_adjacent(matrix, i, j) < 4:
                    indices.append((i, j))
    return indices

def mark_indices(matrix):
    """Return a new matrix with matching indices marked as 'x'"""
    indices = find_matching_indices(matrix)
    result = [list(row) for row in matrix]
    for i, j in indices:
        result[i][j] = 'x'
    return [''.join(row) for row in result]

def cascade_remove(matrix):
    """Remove accessible indices repeatedly until none remain, return total removed"""
    result = [list(row) for row in matrix]
    total_removed = 0
    
    while True:
        # Convert to strings for find_matching_indices
        matrix_str = [''.join(row) for row in result]
        indices = find_matching_indices(matrix_str)
        
        if not indices:
            break
        
        # set the "removed" rolls to . in the matrix 
        for i, j in indices:
            result[i][j] = '.'
        
        total_removed += len(indices)
    
    return total_removed, [''.join(row) for row in result]

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python forklift_replacer.py <input_file>")
        sys.exit(1)
    file_path = sys.argv[1]
    matrix = read_file(file_path)
    
    # Part 1: Single pass
    indices = find_matching_indices(matrix)
    print(f"Part 1 - Total matching indices: {len(indices)}")
    
    # Part 2: Cascade removal
    total_removed, final_matrix = cascade_remove(matrix)
    print(f"Part 2 - Total removed (cascade): {total_removed}")  