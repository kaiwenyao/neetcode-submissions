class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        st = set()
        res = 1 if len(nums) != 0 else 0
        for num in nums:
            if num in st:
                continue
            
            tmp = 1
            t = num + 1
            while t in s:
                tmp += 1
                t += 1
                st.add(t)
                res = max(res, tmp)
        return res
