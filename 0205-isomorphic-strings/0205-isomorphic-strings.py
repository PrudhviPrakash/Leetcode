class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d1={}
        d2={}
        iso=True
        for i in range(len(s)):
            c1=s[i]
            c2=t[i]
            if c1 not in d1 and c2 not in d2:
                d1[c1]=c2
                d2[c2]=c1
            elif c1 not in d1 and c2 in d2:
                if d2[c2]!=c1:
                    iso=False
            elif c1 in d1 and c2 not in d2:
                if d1[c1]!=c2:
                    iso=False
            else:
                if d1[c1]!=c2 or d2[c2]!=c1:
                    iso=False
        return iso
