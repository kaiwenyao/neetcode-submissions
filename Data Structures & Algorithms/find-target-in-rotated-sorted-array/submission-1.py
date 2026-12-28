class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l = 0
        r = n - 1
        while l < r:
            mid = l + r >> 1
            if nums[mid] == target:
                return mid
            if nums[mid] > nums[r]:
                if target < nums[mid]:
                    if target >= nums[l]:
                        r = mid -1
                    else:
                        l = mid + 1
                else:
                    l = mid + 1
            else:
                if target > nums[mid]:
                    if target <= nums[r]:
                        l = mid + 1
                    else:
                        r = mid - 1
                else:
                    r = mid - 1
                    
        return -1 if nums[l] != target else l

