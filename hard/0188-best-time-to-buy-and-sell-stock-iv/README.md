# Best Time to Buy and Sell Stock IV

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

You are given an integer array `prices` where `prices[i]` is the price of a given stock on the `ith` day, and an integer `k`.

Find the maximum profit you can achieve. You may complete at most `k` transactions: i.e. you may buy at most `k` times and sell at most `k` times.

**Note:** You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).

 

Original
Python3
**Example 1:**

```
Input: k = 2, prices = [2,4,1]
Output: 2
Explanation: Buy on day 1 (price = 2) and sell on day 2 (price = 4), profit = 4-2 = 2.

```

**Example 2:**

```
Input: k = 2, prices = [3,2,6,5,0,3]
Output: 7
Explanation: Buy on day 2 (price = 2) and sell on day 3 (price = 6), profit = 6-2 = 4. Then buy on day 5 (price = 0) and sell on day 6 (price = 3), profit = 3-0 = 3.

```

 

**Constraints:**

- 1 <= k <= 100
- 1 <= prices.length <= 1000
- 0 <= prices[i] <= 1000

## Solution

**Language:** Python  
**Runtime:** 26 ms (beats 85.27%)  
**Memory:** 19.2 MB (beats 81.67%)  
**Submitted:** 2026-12-25T06:07:18.847Z  

```py
class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        buy=[float('-inf')]*(k+1)
        sell=[0]*(k+1)
        for i in prices:
            for e in range(1,k+1):
                buy[e]=max(buy[e],sell[e-1]-i)
                sell[e]=max(sell[e],buy[e]+i)
        return sell[k]
```

---

[View on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/)