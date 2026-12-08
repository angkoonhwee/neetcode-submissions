class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        preArr, postArr = [1] * len(nums), [1] * len(nums)
        for i, num in enumerate(nums):
            if i > 0:
                preArr[i] = preArr[i - 1] * nums[i - 1]
        
        for i in range(len(nums) - 2, -1, -1):
            postArr[i] = postArr[i + 1] * nums[i + 1]

        for i in range(len(nums)):
            preArr[i] *= postArr[i]

        return preArr