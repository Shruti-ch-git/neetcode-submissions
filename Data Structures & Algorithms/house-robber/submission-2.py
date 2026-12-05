class Solution:
    def rob(self,nums: List[int]) -> int:
        n=len(nums)
        dp=[0]*(n)
        if n==0:
            return 0
        elif n==1:
            return nums[0]
        elif n==2:
            return max(nums)
        else:
            dp[0],dp[1],dp[2]= nums[0],nums[1], nums[0]+nums[2]
        for i in range(3,n):
            dp[i]=nums[i]+max(dp[i-2], dp[i-3])
        return max(dp[-1],dp[-2])

