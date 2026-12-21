class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left = [0] * n
        right =[0] * n
        right[n - 1] = 0
        
        l = 0
        r = 0
        for i in range(n):
            left[i] = l
            l = max(height[i], l)
            # print(f"left is {left[i]}")
        for i in range(n - 1, -1, -1):
        
            right[i] = r
            r = max(height[i], r)
        

        res = 0
        for i in range(n):
            h = min(left[i], right[i]) - height[i]
            # print(f"left is {left[i]}, right is {right[i]}")
            if h > 0:
                res += h
        return res


            