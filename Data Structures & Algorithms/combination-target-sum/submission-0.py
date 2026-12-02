class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = [] 
        level = [] 

        def dfs(i, currSum): 
            if currSum == target: 
                res.append(level.copy())
                return
            
            if currSum > target: 
                return 
            
            if i >= len(nums): 
                return 
            
            #take the number now 
            level.append(nums[i])
            #keep taking the number 
            dfs(i, currSum + nums[i])
            level.pop() 
            dfs(i+1, currSum)
        
        dfs(0,0)
        return res