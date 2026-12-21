class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        s = set(nums)

        res = 1

        for num in nums:
            if num - 1 in s:
                continue
            tmp = 1
            cur = num
            while cur in s:
                cur += 1
                tmp += 1
            res = max(res, tmp - 1)
        return res
