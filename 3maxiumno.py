def thirdMax(nums):
    nums = sorted(set(nums), reverse=True)
    return nums[2] if len(nums) >= 3 else nums[0]

print(thirdMax([3,2,1]))  
