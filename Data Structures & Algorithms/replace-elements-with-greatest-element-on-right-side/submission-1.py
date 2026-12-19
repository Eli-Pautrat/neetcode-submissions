class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        index = 0
        for i in arr:
            if index == len(arr) - 1:
                arr[len(arr) - 1] = -1
            else:
                arr[index] = max(arr[index+1::])
            index += 1
        return arr
