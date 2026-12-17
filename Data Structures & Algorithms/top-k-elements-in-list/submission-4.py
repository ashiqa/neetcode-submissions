from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = defaultdict(int)
        for num in nums:
            mp[num] += 1
        
        n = len(nums)
        freq = [[] for i in range(n + 1)]
        
        for key, val in mp.items():
            freq[val].append(key)
        res = []
        for i in range(n, -1, -1):
            for num in freq[i]:
                if k == 0:
                    return res
                else:
                    res.append(num)
                    k -= 1
        return res