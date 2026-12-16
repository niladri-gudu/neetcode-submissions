class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        suffix = []
        prod = 1

        for i in range(1, len(nums)):
            prefix.append(prefix[-1] * nums[i - 1])

        for i in range(len(nums) - 1, -1, -1):
            suffix.append(prod)
            prod *= nums[i]
        
        suffix.reverse()

        final = []

        for i in range(len(prefix)):
            final.append(prefix[i] * suffix[i])

        return final