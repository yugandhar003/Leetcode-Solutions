class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        num=str(num)
        n=len(num)
        l,r=0,0
        count=0
        while r<n:
            if (r-l+1)%k==0:
                s=int(num[l:r+1])
                if s!=0 and int(num)%s==0:
                    count+=1
                l+=1
            r+=1
        return count
        