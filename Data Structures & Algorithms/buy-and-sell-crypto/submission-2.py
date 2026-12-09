class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Necesito profit
        # Un minimo
        # Solo podemos vender despues de comprar
        max_min = prices[0]
        profit = 0
        for price in prices:
            print(max_min, price)
            current_profit = price - max_min
            max_min = min(max_min, price)
            profit = max(current_profit, profit)
        return profit 