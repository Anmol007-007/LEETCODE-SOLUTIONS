class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        b1=float('inf')
        s1=0
        b2=float('inf')
        s2=0
        for i in prices:
            b1=min(b1,i)
            s1=max(s1,i-b1)
            b2=min(b2,i-s1)
            s2=max(s2,i-b2)
        return s2

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna