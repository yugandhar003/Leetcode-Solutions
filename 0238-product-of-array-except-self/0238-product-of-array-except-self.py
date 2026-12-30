class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        res=[0]*(n)
        res[0]=1
        for i in range(1,n):
            res[i]=nums[i-1]*res[i-1]
        rightPro=1
        for i in range(n-1,-1,-1):
            res[i]*=rightPro
            rightPro*=nums[i]
        return res

        