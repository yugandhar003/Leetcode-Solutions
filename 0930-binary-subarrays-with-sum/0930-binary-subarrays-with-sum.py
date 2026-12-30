class Solution:
    def rock(self,nums,goal):
        left,right=0,0
        n=len(nums)
        add=0
        cnt=0
        while right<n:
            add+=nums[right]
            while left<=right and add>goal:
                add-=nums[left]
                left+=1
            cnt+=(right-left+1)
            right+=1 
        return cnt
    
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        cnt1=self.rock(nums,goal)
        cnt2=self.rock(nums,goal-1)
        return cnt1-cnt2
       


        