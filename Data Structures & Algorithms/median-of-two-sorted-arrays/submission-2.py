class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums2, nums1 = nums1, nums2

        inf = float('inf')
        m = len(nums1)
        n = len(nums2)
        half = (m + n + 1) >> 1
        l = 0
        r = m
        while l <= r:
            i = l + r >> 1
            j = half - i
            l1 = nums1[i - 1] if i > 0 else -inf
            r1 = nums1[i] if i < m else inf
            l2 = nums2[j - 1] if j > 0 else -inf
            r2 = nums2[j] if j < n else inf
            if l1 <= r2 and l2 <= r1:
                if (m + n) % 2 == 1:
                    return max(l1, l2)
                return (max(l1, l2) + min(r1, r2)) / 2
            elif l1 > r2:
                r = i - 1
            elif l2 > r1:
                l = i + 1
        
            
