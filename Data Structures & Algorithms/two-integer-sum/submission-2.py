class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index, value in enumerate(nums):
            secondIndex = target - value
            if secondIndex in seen:
                return [seen[secondIndex], index]
            seen[value] = index