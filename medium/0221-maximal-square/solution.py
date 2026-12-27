class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        m,n=len(matrix),len(matrix[0])
        dp=[0]*(n+1)
        ans=0
        for i in range(m):
            prev=0
            for j in range(n):
                temp=dp[j+1]
                if matrix[i][j]=='1':
                    dp[j+1]=min(dp[j],dp[j+1],prev)+1
                    ans=max(ans,dp[j+1])
                else:
                    dp[j+1]=0
                prev=temp
        return ans*ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna