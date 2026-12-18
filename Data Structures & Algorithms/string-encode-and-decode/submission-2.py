class Solution:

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