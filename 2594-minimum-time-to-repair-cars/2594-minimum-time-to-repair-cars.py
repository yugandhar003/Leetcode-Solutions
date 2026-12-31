class Solution:
    def repairCars(self, ranks: list[int], cars: int) -> int:
        low,high=1,min(ranks)*(cars**2)
        while low<=high:
            mid=(low+high)//2
            ans=repair(ranks,mid)
            if ans>=cars:
                #ans=mid
                high=mid-1
            else:
                low=mid+1
        return low

def repair(ranks,mid):
    cnt=0
    for i in range(len(ranks)):
        cnt+=int((math.isqrt(mid//ranks[i]))) 
    return cnt
        