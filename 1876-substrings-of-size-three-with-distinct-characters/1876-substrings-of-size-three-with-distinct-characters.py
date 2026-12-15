class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        a=[]
        l=0
        x=''
        for r in range(len(s)):
            x+=s[r]
            if r-l+1==3:
                a.append(x)
                x=x[1:]
                l+=1
        c=0
        for i in a:
            if len(set(i))==3:
                c+=1
        return c


                
