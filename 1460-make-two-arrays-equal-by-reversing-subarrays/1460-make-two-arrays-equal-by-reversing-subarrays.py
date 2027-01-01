class Solution:
    def canBeEqual(self, target: list[int], arr: list[int]) -> bool:
        d1={}
        d2={}
        target=sorted(target)
        arr=sorted(arr)
        valid=True
        for i in target:
            d1[i]=d1.get(i,0)+1
        for i in arr:
            d2[i]=d2.get(i,0)+1
        # print(d1)
        # print(d2)
        for key, val in d1.items():
            if key not in arr:
                valid=False
        for key in d1:
            if d1[key]!=d2.get(key,0):
                valid=False
        return valid
        


        