class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        def fun(dicia, dicib):
            if len(dicia) != len(dicib):
                return False
            for i in dicia:
                if i not in dicib or dicia[i] != dicib[i]:
                    return False
            return True

        dicia = {}
        dicib = {}

        for i in p:
            if i not in dicib:
                dicib[i] = 1
            else:
                dicib[i] += 1

        l = 0
        an = []
        k = len(p)

        for r in range(len(s)):
            val = s[r]

            if val not in dicia:
                dicia[val] = 1
            else:
                dicia[val] += 1

            if r - l == k:
                lval = s[l]
                dicia[lval] -= 1
                if dicia[lval] == 0:
                    del dicia[lval]
                l += 1

            if r - l + 1 == k:
                if fun(dicia, dicib):
                    an.append(l)

        return an