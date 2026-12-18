class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_p = float('inf')
        res = 0
        for num in prices:
            if num < min_p:
                min_p = num
            else:
                res = max(res, num - min_p)
        return res