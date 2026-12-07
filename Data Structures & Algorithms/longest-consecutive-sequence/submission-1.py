class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        count = 0

        for num in numSet:
            tmpCnt = 0
            if num - 1 not in numSet: # start of a run
                x = num
                while x in numSet:
                    tmpCnt += 1
                    x += 1
                count = max(count, tmpCnt) 

        return count
