class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mp = set()
        for elem in nums:
            if elem in mp:
                return True
            else:
                mp.add(elem)
        return False