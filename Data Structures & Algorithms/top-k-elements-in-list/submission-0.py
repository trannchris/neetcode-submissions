class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums) + 1)]

        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        
        for num, cnt in counts.items():
            freq[cnt].append(num)
        
        result = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                result.append(num)
                if len(result) == k:
                    return result