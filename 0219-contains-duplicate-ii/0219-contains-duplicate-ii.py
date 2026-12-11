class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        arr={}
        for i in range(len(nums)):
            if nums[i] in arr and abs(i-arr[nums[i]])<=k:
                return True
            arr[nums[i]]=i
        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna