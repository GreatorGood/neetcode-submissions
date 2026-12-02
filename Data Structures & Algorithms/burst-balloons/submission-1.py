

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {}
        def dfs(left,right):
            if left > right:
                return 0
            
            if memo.get((left,right)) is not None:
                return memo[(left,right)]
            
            res = float('-inf')
            left_wall = nums[left - 1] if left - 1 >= 0 else 1
            right_wall = nums[right + 1] if right + 1 < n else 1

            for i in range(left,right+1):
                coins = left_wall * nums[i] * right_wall
                res = max(res, (coins+dfs(left,i-1) + dfs(i+1,right)))
            
            memo[(left,right)] = res
            return res
        
        return dfs(0,n-1)
        



