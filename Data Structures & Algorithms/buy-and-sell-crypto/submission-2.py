class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        max = 0
        for i in range(1, len(prices)):
            if prices[i] < prices[buy]:
                buy = i
            sell = prices[i]
            profit = prices[i] - prices[buy]
            max = profit if profit > max else max
        return max

        