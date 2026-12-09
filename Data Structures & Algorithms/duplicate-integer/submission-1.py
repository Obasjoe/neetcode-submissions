class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        if len(nums) == 0 or len(nums) == 1:
            return False

        count = set()

        for num in nums:
            if num not in count:
                count.add(num)
            else:
                return True

        return False