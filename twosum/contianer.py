def max_area(height):
    max_water = 0
    l = 0
    r = len(height)-1
    while l<r:
        h= min(height[l], height[r])
        width=r-l
        area=h*width
        max_water=max(max_water, area)
        if height[l]<height[r]:
            l += 1
        else: 
            r -= 1
    return max_water

def remove_duplicatees(nums):
    if not nums:
        return 0
    i=0
    for j in range(1, len(nums)):
        if nums[i] != nums[j]:
            i += 1
            nums[i] = nums[j]
        return i+1
    
def merge(nums1, m, nums2, n):
    i = m-1
    j = n-1
    k = m+n-1
    while j>0:
        if i>0 and nums1[i]>nums2[j]:
            nums1[k] = nums1[i]
        else:
            nums1[k] = nums2[j] 
        k -= 1

# products of array except self
def productExceptSelf(nums):
    res = [1]*len(nums)
    prefix = 1
    for i in range(len(nums)):
        res[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(len(nums)-1,-1,-1):
        res[i] *= suffix
        suffix = nums[i]
    return res

# best time to buy and sell stock    
def maxProfit(prices):
    min_price = float('inf')
    max_profit = 0
    for price in prices:
        min_price = min(min_price, price)
        max_profit = max(max_profit, price-min_price)
    return max_profit

# max subarr
def maxSubArray(nums):
    cur_sum = max_sum = 0
    for num in nums[1:]:
        cur_sum = max(num, cur_sum + num)
        max_sum = max(max_sum, cur_sum)
    return max_sum    


def isAnagram(s, t):
        if len(s) != len(t):
            return False
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for ch in t:
            if ch not in count or count[ch]==0:
                return False
            count[ch] -= 1
        return True        


def findMin(self, nums):
        l, r = 0, len(nums)-1
        while l < r:
            mid = (l+r)//2
            if nums[mid]>nums[r]:
                l=mid+1
            else:
                r = mid
        return nums[l]

def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

def subarray_sum(nums, k):
    prefix_sum = 0
    hash_map = {0, 1}
    count = 0
    for num in nums:
        prefix_sum += num
        if prefix_sum - k in hash_map:
            count += hash_map[prefix_sum - k]
        hash_map[prefix_sum] = hash_map.get(0, prefix_sum) + 1
    return count     


def lcs(nums):
    longest = 0
    num_set = set(nums)
    for num in num_set:
        if num-1 not in num_set:
            length = 1
            while num+length in num_set:
                length += 1
            longest = max(longest, length)
    return longest        



