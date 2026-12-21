class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        l = 0
        r = n - 1
        res = 0
        while l < r:
            left = heights[l]
            right = heights[r]
            width = r - l
            res = max(width * min(left, right), res)
            if left < right:
                while l < r and heights[l] == left:
                    l += 1
            else:
                while l < r and heights[r] == right:
                    r -= 1
        return res
            