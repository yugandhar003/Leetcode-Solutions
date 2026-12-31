class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n=len(edges)
        dic={}
        for i in range(n):
            for j in range(len(edges[i])):
                dic[edges[i][j]]=dic.get(edges[i][j],0)+1 
        #print(dic)
        for key,val in dic.items():
            if dic[key]==n:
                return key

        