class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        firstmax=-1
        secondmax=-1
        n=len(nums)
        for i in range(n):
            if nums[i]>firstmax:
                secondmax=firstmax
                firstmax=nums[i]
            elif nums[i]>secondmax:
                secondmax=nums[i]
        if secondmax+secondmax<=firstmax:
            return nums.index(firstmax)
        return -1
                
       