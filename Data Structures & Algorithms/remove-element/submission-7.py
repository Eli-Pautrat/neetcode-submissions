class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        #return length of end_list, list of nums w/o val
        k = 0
        for i in nums:
            if i != val:
                k += 1
        for u in range(len(nums) - k):
            nums.remove(val)
        return k