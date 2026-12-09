class Solution:
    def moveZeroes(self, nums: List[int]) -> None:

        writepos = 0

        for readpos in range(len(nums)):
            if nums[readpos] != 0:
                nums[writepos] = nums[readpos]
                writepos += 1
        
        while writepos < len(nums):
            nums[writepos] = 0
            writepos += 1

        """
        Do not return anything, modify nums in-place instead.
        """
