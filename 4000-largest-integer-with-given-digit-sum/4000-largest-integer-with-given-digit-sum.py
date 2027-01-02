class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        maxnum=-1
        for i in range(0,(10**n)):
            ans=str(i)
            lst=[int(i) for i in ans]
            if sum(lst)==s:
                maxnum=max(maxnum,int(ans))
        return maxnum
        