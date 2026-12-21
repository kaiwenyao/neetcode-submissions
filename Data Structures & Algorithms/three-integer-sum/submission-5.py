class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        i = 0
        res = []
        while i < n:
            cur = nums[i]
            target = -cur
            l = i + 1
            r = n - 1
            tmp = []
            while l < r:
                left = nums[l]
                right = nums[r]
                if left + right == target:
                    tmp.append([left, right])
                    while l < r and nums[l] == left:
                        l += 1
                    while l < r and nums[r] == right:
                        r -= 1
                elif left + right < target:
                    while l < r and nums[l] == left:
                        l += 1
                else:
                    while l < r and nums[r] == right:
                        r -= 1
            while i < n and nums[i] == cur:
                i += 1
            for t in tmp:
                res.append([cur] + t)
        return res


            
