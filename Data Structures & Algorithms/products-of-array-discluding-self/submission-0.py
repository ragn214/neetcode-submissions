class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # output = [1]*len(nums)
        # prefix_product = [1]*len*(nums)
        # suffix_product = [1]*len*(nums)
        prefix = [1]*len(nums)
        suffix = [1]*len(nums)
        output = [1]*len(nums)
        for i in range(len(nums)):
            if i > 0:
                prefix[i] = prefix[i-1] * nums[i-1]
                suffix[len(nums)-i-1] = suffix[len(nums)-i] * nums[len(nums)-i]

        for i in range(len(output)):
            output[i] = prefix[i]*suffix[i]

        return output