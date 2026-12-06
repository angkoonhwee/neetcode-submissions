class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + '#' + s
        
        return res # 5#Hello5#World


    def decode(self, s: str) -> List[str]:
        res = []
        idx = 0
        sLen = ""
        while idx < len(s):
            if s[idx] == '#':
                end = int(sLen)
                idx += 1
                res.append(s[idx:idx + end]) 
                idx += end
                sLen = ""
            else:
                sLen += s[idx]
                idx += 1
        return res

