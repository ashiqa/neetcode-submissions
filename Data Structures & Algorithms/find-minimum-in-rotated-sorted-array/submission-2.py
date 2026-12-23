class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if nums[mid] > nums[-1]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]