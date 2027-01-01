class Solution:
    def minimumSum(self, num: int) -> int:
        s=str(num)
        lst=[]
        for i in s:
            lst.append(int(i))
        lst.sort()
        num1=lst[0]*10+lst[3]
        num2=lst[1]*10+lst[2]
        return num1+num2