class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        presum=0
        cnt=0
        dic={0:1}
        for i in nums:
            presum+=i
            remove=presum-goal 
            cnt+=dic.get(remove,0)
            dic[presum]=dic.get(presum,0)+1
        return cnt

        