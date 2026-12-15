from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = defaultdict(list)
        for item in strs:
            key = [0] * 26
            for i in range(len(item)):
                key[ord(item[i]) - ord("a")] += 1
            mp[tuple(key)].append(item)
        return list(mp.values())