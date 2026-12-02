class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Necesito profit
        # Un minimo
        # Solo podemos vender despues de comprar
        min_buy = prices[0]
        profit = 0
        for price in prices:
            current_profit = price - min_buy
            profit = max(current_profit, profit)
            if price < min_buy:
                min_buy = price
        return profit
        