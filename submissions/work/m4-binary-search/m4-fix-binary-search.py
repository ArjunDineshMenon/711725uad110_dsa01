def search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:                # something left to look at
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            low = mid + 1             # target is to the right
        else:
            high = mid - 1            # target is to the left
    return -1


print(search([1, 3, 5, 7], 7))
