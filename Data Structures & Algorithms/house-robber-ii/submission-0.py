class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        
        dp_first = [nums[0], max(nums[0], nums[1])]
        dp_second = [nums[1], max(nums[1], nums[2])]

        for i in range(2, n - 1):
            dp_first[0], dp_first[1] = dp_first[1], max(dp_first[0] + nums[i], dp_first[1])
        
        for i in range(3, n):
            dp_second[0], dp_second[1] = dp_second[1], max(dp_second[0] + nums[i], dp_second[1])

        return max(dp_first[1], dp_second[1])