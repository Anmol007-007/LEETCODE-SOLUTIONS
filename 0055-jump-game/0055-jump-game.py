class Solution:
    def canJump(self, nums: List[int]) -> bool:
        curr= 0
        for i in range(len(nums)):
            if i>curr:
                return False
            curr =max( curr , (i+nums[i]))
            if curr>=len(nums)-1:
                return True
        return True


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna