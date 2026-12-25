class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        buy=[float('-inf')]*(k+1)
        sell=[0]*(k+1)
        for i in prices:
            for e in range(1,k+1):
                buy[e]=max(buy[e],sell[e-1]-i)
                sell[e]=max(sell[e],buy[e]+i)
        return sell[k]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna