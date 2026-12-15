class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        l=0
        m=0
        c=0
        for r in range(len(arr)):
            m+=arr[r]
            if r-l+1==k:
                if m/k>=threshold:
                    c+=1
                m-=arr[l]
                l+=1
            
        return c
