class Solution:

    def encode(self, strs: List[str]) -> str:
        res, back, total = "", "|", 0
        for s in strs:
            res += s
            total += len(s)
            back += str(len(s))
            back += "|"
        back += str(total)
        res += back # to know where separator info should start from
        return res


    def decode(self, s: str) -> List[str]:
        tmp = s.rfind("|") # e.g. tmp = 14 ; empty string will encode into "|0"
        separatorStart = int(s[tmp + 1:]) # should convert to 10; empty string -> 0

        res = []
        curr = 0
        idxS = ""
        for c in s[separatorStart + 1:]: # should only be processing "|5|5|10"
            if c == "|":
                # Finished decoded 1 str
                end = curr + int(idxS)
                res.append(s[curr:end])
                curr = end                
                idxS = "" # reset idx 
            else:
                idxS += c
        return res



