class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() # O(nlogn)
        # twoSum helper fn
        def twoSum(start: int, target: int) -> List[List[int]]: # finds all pairs that fulfills target
            l,r = start, len(nums) - 1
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
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
            return res
        
        res = []
        for i, num in enumerate(nums):
            if num > 0: # early exit
                break
            if i > 0 and num == nums[i - 1]:
                continue
            target = 0 - num
            match = twoSum(i + 1, target)
            for m in match:
                m.append(num)
                res.append(m)

        return res