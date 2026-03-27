def next_greater(nums):
    n = len(nums)
    res = [-1]*n
    for i in range(n):
        for j in range(i+1, n):
            if nums[j] > nums[i]:
                res[i] = nums[j]
                break
    return res
nums = [2, 1, 3]
print(next_greater(nums))        
