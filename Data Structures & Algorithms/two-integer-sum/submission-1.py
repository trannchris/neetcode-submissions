class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsDict = {}

        for i, v in enumerate(nums):
            complement = target - v
            if complement in numsDict:
                return [numsDict[complement], i]
            numsDict[v] = i
        
        return False