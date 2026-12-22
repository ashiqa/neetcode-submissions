class Solution:
        
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        right = [n] * n
        left = [-1] * n
        stack = []
        for i in range(len(heights)):
            while len(stack) > 0 and heights[stack[-1]] > heights[i]:
                bar_id = stack.pop()
                right[bar_id] = i
            stack.append(i)
        stack = []
        for i in range(len(heights)-1, -1, -1):
            while len(stack) > 0 and heights[stack[-1]] > heights[i]:
                bar_id = stack.pop()
                left[bar_id] = i
            stack.append(i)
        maxArea = 0
        
        for i in range(n):
            maxArea = max(maxArea, (right[i] - left[i] - 1) * heights[i])
        return maxArea
