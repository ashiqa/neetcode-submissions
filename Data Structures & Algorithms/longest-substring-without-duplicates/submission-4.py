class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mp = {}
        l, res = 0, 0
        for idx, c in enumerate(s):
            if c in mp and mp[c] >= l:
                l = mp[c] + 1
            mp[c] = idx
            
            res = max(res, idx - l + 1)
        return res