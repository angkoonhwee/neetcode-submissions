class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = [0] * 26
        l = r = maxFreq = maxLen = 0

        while r < len(s):
            freq[ord(s[r]) - ord('A')] += 1
            maxFreq = max(maxFreq, freq[ord(s[r]) - ord('A')])
            # Reset and check before l shifts
            if r - l + 1 - maxFreq > k:
                freq[ord(s[l]) - ord('A')] -= 1
                l += 1
            maxLen = max(maxLen, r - l + 1)
            r += 1


        return maxLen



