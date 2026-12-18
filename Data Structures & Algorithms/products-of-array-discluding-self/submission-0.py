class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [0] * n
        suffix = [0] * n
        res = [1] * n

        prod = 1
        for i in range(n):
            prefix[i] = prod
            prod = prod * nums[i]

        prod = 1
        for i in range(n - 1, -1, -1):
            suffix[i] = prod
            prod = prod * nums[i]
        
        for i in range(n):
            res[i] = prefix[i] * suffix[i]

        return res