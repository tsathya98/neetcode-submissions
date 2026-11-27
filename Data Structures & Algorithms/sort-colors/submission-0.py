class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        fast, slow = 0, 0
        # Target bringing 0's to front
        for fast in range(len(nums)):
            if nums[fast] == 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow+=1
        # Target bringing 2's to end
        slow = len(nums) - 1
        for fast in range(len(nums)-1, -1, -1):
            if nums[fast] == 2:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow-=1