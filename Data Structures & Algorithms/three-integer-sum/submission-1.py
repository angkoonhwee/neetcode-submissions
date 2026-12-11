class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() # O(nlogn)
        # twoSum helper fn
        def twoSum(nums: List[List[int]], target: int) -> List[List[int]]: # finds all pairs that fulfills target
            l,r = 0, len(nums) - 1
            res = []
            while l < r:
                total = nums[l] + nums[r]
                if total < target:
                    l += 1
                elif total > target:
                    r -= 1
                else:
                    res.append([nums[l], nums[r]])
                    l += 1
            return res
        
        res = []
        for i, num in enumerate(nums):
            target = 0 - num
            match = twoSum(nums[i + 1:], target)
            for m in match:
                m.append(num)
                if m not in res:
                    res.append(m)

        return res