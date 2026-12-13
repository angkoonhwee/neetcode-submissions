class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        # contains dupe check in window then move to the 
        l, r = 0, 1
        maxLen = 0
        lastAppeared = {s[l]: l}

        while r < len(s):
            c = s[r]
            if c not in lastAppeared:
                # no repeat
                lastAppeared[c] = r
            else:
                # repeated; if last appeared in range move l to most recent occurrence + 1
                if lastAppeared[c] >= l:
                    l = lastAppeared[c] + 1
                lastAppeared[c] = r

            r += 1
            maxLen = max(maxLen, r - l)

        return maxLen

        