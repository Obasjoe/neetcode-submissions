class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        difhash = {}
        res = []

        for index, num in enumerate(nums):
            diff = target - num
            if diff in difhash:
                return [difhash[diff], index]
            difhash[num] = index
        return res