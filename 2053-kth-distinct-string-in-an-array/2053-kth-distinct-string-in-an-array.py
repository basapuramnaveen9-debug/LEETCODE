class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        l=[]
        for i in arr:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i,j in d.items():
            if j==1:
                l.append(i)
        if k<=len(l):
            return l[k-1]
        else:
            return ""
        