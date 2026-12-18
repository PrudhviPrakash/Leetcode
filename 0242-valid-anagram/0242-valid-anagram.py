class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if  len(s)!=len(t):
            return False
        d1={}
        for i in s:
            if i not in d1:
                d1[i]=1
            else:
                d1[i]+=1
        for i in t:
            if i not in d1:
                return False
            else:
                d1[i]-=1
            if d1[i]==0:
                del d1[i]
        if len(d1)!=0:
            return False 
        else:
            return True
        