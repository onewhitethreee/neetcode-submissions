class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        x = {}
        for index, number in enumerate(nums):
            c = target - number
            if c in x:
                return [x[c], index]
            x[number] = index
