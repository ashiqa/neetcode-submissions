from collections import defaultdict
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        res = 0

        for num in nums:
            if num - 1 not in num_set:
                x = num
                len = 0
                while (x in num_set):
                    len += 1
                    x = x + 1
                res = max(res, len)
        return res
