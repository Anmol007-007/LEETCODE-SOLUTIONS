class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        ans=[]
        if not nums:
            return []
        st=nums[0]
        for i in range(1,len(nums)+1):
            if i==len(nums) or nums[i] !=nums[i-1]+1:
                if st==nums[i-1]:
                    ans.append(str(st))
                else:
                    ans.append(f"{st}->{nums[i-1]}")
                if i<len(nums):
                    st=nums[i]
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna