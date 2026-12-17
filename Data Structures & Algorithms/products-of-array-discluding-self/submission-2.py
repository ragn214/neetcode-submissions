class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1]*n
        suffix = [1]*n
        output = [1]*n
        for i in range(1,len(nums)):
            prefix[i] = prefix[i-1] * nums[i-1]
            suffix[n-i-1] = suffix[n-i] * nums[n-i]

        for i in range(n):
            output[i] = prefix[i]*suffix[i]

        return output