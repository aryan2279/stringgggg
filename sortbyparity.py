def sortArrayByParity(nums):
    return [x for x in nums if x % 2 == 0] + [x for x in nums if x % 2 != 0]

print(sortArrayByParity([3,1,2,4])) 
