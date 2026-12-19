class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_ones = 0
        current_ones = 0
        for i in nums:
            if i == 1:
                current_ones += 1
                if max_ones < current_ones:
                    max_ones = current_ones
            else:
                current_ones = 0
        return max_ones
            