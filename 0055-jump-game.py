class Solution:
    def canJump(self, nums: list[int]) -> bool:
        furthest_i = 0
        for i in range(len(nums)):
            if furthest_i < i:
                return False
            furthest_i = max(furthest_i, i + nums[i])
        return True