class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        maxLeft = 0
        maxRight = 0
        water = 0
        right = [0] * n
        left = [0] * n
        
        for i in range(n):
            left[i] = maxLeft
            maxLeft = max(maxLeft, height[i])
        
        for i in range(n - 1, -1 , -1):
            right[i] = maxRight
            maxRight = max(maxRight, height[i])
        
        for i in range(n):
            
            water += max(0, min(left[i], right[i]) - height[i])
        

        return water
