from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        S = dict(Counter(s))
        T = dict(Counter(t))
        return S == T
        