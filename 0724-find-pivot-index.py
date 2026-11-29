class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left = [0] * len(nums)
        total = sum(nums)
        if total - nums[0] == 0:
            return 0
        for i in range(1, len(nums)):
            left[i] = left[i-1] + nums[i-1]
            if left[i] == total - nums[i] - left[i]:
                return i
        return -1

        # total = sum(nums)
        # left = 0
        # for i, x in enumerate(nums):
        #     if left == total - left - x:
        #         return i
        #     left += x
        # return -1
