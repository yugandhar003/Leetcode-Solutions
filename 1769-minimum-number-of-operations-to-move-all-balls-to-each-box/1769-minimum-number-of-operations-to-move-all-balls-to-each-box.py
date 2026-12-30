class Solution:
    def minOperations(self, boxes: str) -> list[int]:
        n=len(boxes)
        answer=[0]*n
        for i in range(n):
            add=0
            for j in range(n):
                if boxes[j]=='1':
                    add+=(abs(i-j))
            answer[i]=add 
        return answer
        