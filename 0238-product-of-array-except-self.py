class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix = [1] * len(nums) 
        suffix = [1] * len(nums) 
        for i in range(1, len(nums)):
            prefix[i] = nums[i-1] * prefix[i-1]
            suffix[len(nums)-1-i] = nums[len(nums)-i] * suffix[len(nums)-i]
        return  [x*y for x,y in zip(prefix, suffix)]
