from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mp = defaultdict(int)
        
        # frequency map <number, frequency>
        for num in nums:
            mp[num] += 1
        
        n = len(nums)

        # bucket indexed at frequency, max possible freq = length of array
        freq = [[] for i in range(n + 1)]
        
        # stores all elements sharing that frequency 
        for key, val in mp.items():
            freq[val].append(key)
        
        res = []

        # loop from max freq to least
        # add element to the list, reduce k
        # once k = 0, res is populated
        for i in range(n, -1, -1):
            for num in freq[i]:
                if k == 0:
                    return res
                else:
                    res.append(num)
                    k -= 1
        return res