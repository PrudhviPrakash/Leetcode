class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l=[]
        l=l+nums
        l.append(target)
        l.sort()
        for i in range(len(l)):
            if l[i]==target:
                return i