class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        cheapest = prices[0]
        max_profit = 0
        for p in prices:
            cheapest = min(cheapest, p)
            max_profit = max(max_profit, p - cheapest)
        return max_profit