class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxpro=float('-inf')
        n=len(nums)
        pre,suf=1,1
        for i in range(n):
            if pre==0:
                pre=1
            if suf==0:
                suf=1 
            pre*=(nums[i])
            suf*=(nums[n-i-1])
            maxpro=max(maxpro,max(pre,suf))
        return maxpro
        