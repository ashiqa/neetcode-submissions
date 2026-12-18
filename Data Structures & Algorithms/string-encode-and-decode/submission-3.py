class Solution:
    # we cant use just a delimiter as it can be a valid char in string
    # storing length of string at start can give a good idea about where the string starts and ends 
    # 3124 - 3 could be the length and 124 the string, we might end up reading 1234 as the length prefix. Need a delmiter to spearate the length prefix and the start of the actual string 
    # length#string
    def encode(self, strs: List[str]) -> str:
        res = ""
        for st in strs:
            res = res + (str(len(st)) + '#' + st)
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
   
        num = 0 
        res = []
        i = 0

        while (i < len(s)):
            num = 0
            while s[i] != '#':
                num = num * 10 + int(s[i])
                i += 1
            i += 1
            res.append("" + s[i: i + num])
            i += num
            
        return res