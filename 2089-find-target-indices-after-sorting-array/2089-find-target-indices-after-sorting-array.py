class Solution:
    def targetIndices(self, nums: list[int], k: int) -> list[int]:
        nums=sorted(nums)
        ans1=lower(nums,k)
        ans2=upper(nums,k)
        lst=[i for i in range(ans1,ans2+1)]
        return lst

def lower(nums,k):
    n=len(nums)
    low,high=0,n-1
    while low<=high:
        mid=(low+high)//2
        if nums[mid]>=k:
            high=mid-1
        else:
            low=mid+1
    return low 
def upper(nums,k):
    n=len(nums)
    low,high=0,n-1
    while low<=high:
        mid=(low+high)//2
        if nums[mid]>k:
            high=mid-1
        else:
            low=mid+1
    return high
        