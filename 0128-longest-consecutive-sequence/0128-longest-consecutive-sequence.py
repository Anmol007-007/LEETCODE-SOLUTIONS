class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        maxi=0
        s=set(nums)
        for i in s:
            if i-1 not in s:
                l=1
                while i+l in s:
                    l+=1
                maxi=max(maxi,l)
        return maxi

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna