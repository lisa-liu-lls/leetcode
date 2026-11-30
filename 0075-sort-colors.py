class Solution:
    def sortColors(self, nums: list[int]) -> None:
        zero = one = 0
        two = len(nums) - 1
        while zero <= two:
            if nums[one] == 0:
                nums[one], nums[zero] = nums[zero], nums[one]
                one += 1
                zero += 1
            elif nums[one] == 1:
                one += 1
            elif nums[one] == 2:
                nums[one], nums[two] = nums[two], nums[one]
                two -= 1

        
        # nums_copy = nums.copy()
        # i = 0
        # while i < len(nums):
        #     if nums[i] == 0:
        #         nums.insert(0, nums.pop(i))
        #     elif nums[i] == 2:
        #         nums.insert(len(nums), nums.pop(i))
            
        #     if nums == nums_copy:
        #         i += 1
        #     nums_copy = nums.copy()



        