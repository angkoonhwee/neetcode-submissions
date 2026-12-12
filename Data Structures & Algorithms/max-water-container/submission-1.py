class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1

        maxVol = 0
        while l < r:
            minHeight = min(heights[l], heights[r])
            maxVol = max(maxVol, (r - l) * minHeight) # invariant: maxVol equals the best area or best pair (i, j) where i, j satisfies l <= i < j <= r

            # discarding search space -> moving taller side can only shrink width without raising the height cap so shorter side is the only one worth moving
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
            
        return maxVol
