class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        n = len(nums)
        r = n - 1

        while l <= r:
            mid = l + r >> 1
            if nums[l] <= nums[mid] <= nums[r]:
                return nums[l]
            elif nums[l] <= nums[mid]:
                l = mid + 1
            else:
                r = mid
        return nums[l]