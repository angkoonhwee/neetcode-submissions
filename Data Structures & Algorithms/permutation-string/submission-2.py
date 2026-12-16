from collections import Counter 

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        freq1 = [0] * 26
        freq2 = [0] * 26
        l = r = 0

        while r <= len(s2):
            if r < len(s1): # build up initial map
                freq1[ord(s1[r]) - ord('a')] += 1
                freq2[ord(s2[r]) - ord('a')] += 1
                r += 1
                continue
            # r exclusive solution
            if freq1 == freq2:
                return True
            if r == len(s2):
                return False
            # shift window to the left
            freq2[ord(s2[l]) - ord('a')] -= 1
            freq2[ord(s2[r]) - ord('a')] += 1 
            l += 1
            r += 1
            
        
        return False


