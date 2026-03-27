# def twoSum(s, target):
#     seen = {}
#     for i, num in enumerate(s):
#         complement = target - num
#         if complement in seen:
#             return [i, seen[complement]]
#         seen[num] = i
#     return []

# result = twoSum([4, 5, 6], 10)
# print(result)

def two_sum(s, target):
    left, right = 0, len(s)-1
    total = s[left] + s[right]
    while left < right:
        if total == target:
            return [left+1, right+1]
        elif total < target:
            left += 1
        else :
            right -= 1
numbers = [2, 3, 4]
target = 6

print(two_sum(numbers, target))                

