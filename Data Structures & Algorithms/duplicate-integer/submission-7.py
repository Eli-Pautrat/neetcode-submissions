class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dups = len(nums) - len(set(nums))
        if dups >= 1:
            return True    
        return False