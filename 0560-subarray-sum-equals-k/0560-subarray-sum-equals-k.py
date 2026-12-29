class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        dic={0:1}
        presum=0
        count=0
        for i in nums:
            presum+=i 
            remove=presum-k 
            count+=dic.get(remove,0)
            dic[presum]=dic.get(presum,0)+1
        return count
        

        
        