class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        min_price = prices[0]
        for price in prices:
                min_price = min(min_price, price)
                print(min_price)
                cal_profit = price - min_price
                profit = max(profit, cal_profit)

        return profit