class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        for i in nums:
            num = i
            length = 0
            while num in nums:
                length += 1
                num += 1
            
            longest = max(length, longest)
        
        return longest