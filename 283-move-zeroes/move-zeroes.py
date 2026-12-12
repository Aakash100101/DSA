class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        left=0
        for right in range(len(nums)):
            if nums[right]!=0:
                if left!=right:

                    nums[right],nums[left]=nums[left],nums[right]
                left+=1

        """
        Do not return anything, modify nums in-place instead.
        """
        