class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1

        maxVol = 0
        while l < r:
            minHeight = min(heights[l], heights[r])
            maxVol = max(maxVol, (r - l) * minHeight)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
            
        return maxVol
