def contains_duplicate(nums):
    # Brute force: compare every pair of items          -> O(n²)
    # Better: remember the numbers you have seen in a set -> O(n)
    return len(nums) > len(set(nums))


print(contains_duplicate([1, 2, 3, 1]))
print(contains_duplicate([1, 2, 3, 4]))
