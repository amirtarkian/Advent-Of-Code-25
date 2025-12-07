import sys

def read_file(file_path):
    ranges = []
    items = []
    with open(file_path, "r") as file:
        for line in file:
            stripped = line.strip()
            if not stripped:
                continue
            if "-" in stripped:
                start, end = stripped.split("-")
                ranges.append((int(start), int(end)))
            else:
                items.append(int(stripped))
    return ranges, items

def merge_ranges(ranges):
    sorted_ranges = sorted(ranges, key=lambda rng: (rng[0], rng[1]))
    merged = []
    current_start, current_end = sorted_ranges[0]
    for start, end in sorted_ranges[1:]:
        if start <= current_end + 1:
            current_end = max(current_end, end)
        else:
            merged.append((current_start, current_end))
            current_start, current_end = start, end
    merged.append((current_start, current_end))
    return merged


def is_fresh(item, ranges):
    """Check whether the item falls inside any range of interest."""
    for range_start, range_end in ranges:
        if range_start <= item <= range_end:
            return True
        if item < range_start:
            return False
    return False


def count_possible_fresh_ingredients(ranges):
    return sum(end - start + 1 for start, end in ranges)


def check_freshness(file_path):
    ranges, items = read_file(file_path)
    merged_ranges = merge_ranges(ranges)

    fresh_count = sum(1 for item in items if is_fresh(item, merged_ranges))
    total_possible = count_possible_fresh_ingredients(merged_ranges)

    print(
        f"So, in this example, {fresh_count} of the available ingredient IDs are fresh."
    )
    print(
        f"Total possible fresh ingredient IDs from ranges: {total_possible}"
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python freshness_checker.py <input_file>")
        sys.exit(1)
    file_path = sys.argv[1]
    check_freshness(file_path)