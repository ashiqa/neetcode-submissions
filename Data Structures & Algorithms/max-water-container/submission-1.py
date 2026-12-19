class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        maxA = 0
        while l < r:
            minLen = min(heights[l], heights[r])
            maxA = max(maxA, (r - l) * minLen)
            
            if minLen == heights[l]:
                l += 1
            elif minLen == heights[r]:
                r -= 1
        return maxA