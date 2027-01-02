class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        arr=[]
        for i in nums:
            idx= bisect_left(arr,i)
            if idx==len(arr):
                arr.append(i)
            else:
                arr[idx]=i
        return len(arr)