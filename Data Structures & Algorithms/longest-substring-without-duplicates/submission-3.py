class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = r = 0
        maxLen = 0
        lastAppeared = {}

        while r < len(s):
            c = s[r]
            if lastAppeared.get(c, -1) >= l:
                l = lastAppeared[c] + 1

            lastAppeared[c] = r
            r += 1
            maxLen = max(maxLen, r - l)

        return maxLen

        