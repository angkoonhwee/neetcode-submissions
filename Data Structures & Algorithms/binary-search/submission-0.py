class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)
        
        while l < r:
            curr = (l + r) // 2
            if nums[curr] == target:
                return curr
            if nums[curr] < target:
                l = curr + 1
            else:
                r = curr
        
        return -1