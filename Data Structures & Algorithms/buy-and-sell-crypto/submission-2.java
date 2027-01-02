class Solution {
    public int maxProfit(int[] prices) {
        int cheapest = prices[0];
        int max_profit = 0;

        for (int p : prices) {
            cheapest = Math.min(cheapest, p);
            max_profit = Math.max(max_profit, p-cheapest);
        }
        return max_profit;
    }
}
