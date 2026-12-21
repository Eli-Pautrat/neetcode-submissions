class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        new_list = {}
        for i in range(len(nums)):
            j = target - nums[i]
            if j in new_list:
                return [new_list[j], i]
            else:
                new_list[nums[i]] = i