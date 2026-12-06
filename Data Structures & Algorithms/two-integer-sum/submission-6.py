class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        soln_map = {}
        for i, num in enumerate(nums):
            soln = target - num
            if soln in soln_map:
                return [soln_map[soln], i]
            else:
                soln_map[num] = i

