class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def search(lo, hi):
            while (lo <= hi):
                mid = lo + (hi -lo) // 2
                if nums[mid] == target:
                    return mid
                elif nums[mid] > target:
                    hi = mid - 1
                else:
                    lo = mid + 1
            return -1

        lo, hi = 0, len(nums)
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if nums[mid] > nums[-1]:
                lo = mid + 1
            else:
                hi = mid
        
        res = search(0, lo)
        if res != -1:
            return res
    
        res = search(lo, len(nums) - 1)
        if res != -1:
            return res

        return -1