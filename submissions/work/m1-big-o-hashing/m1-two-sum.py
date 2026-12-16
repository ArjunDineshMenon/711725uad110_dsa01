def two_sum(nums, target):
  seen = {}
  for i, n in enumerate(nums):
    diff= target - nums[i]
    if diff in seen:
      return [seen[diff], i]
    seen[n] = i
    

  
  
    # Return [i, j] with nums[i] + nums[j] == target and i < j.
   


print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
