# Input: prices = [7,1,5,3,6,4]
# Output: 5
# Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
# Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.

def maxProfit(prices: List[int]) -> int:
    max_profit = 0
    min_price = prices[0]
    for i in range(1,len(prices)):
        max_profit = max(prices[i]-min_price,max_profit)
        if prices[i] < min_price:
            min_price = prices[i]
        # min_price = min(min_price,prices[i])

    return max_profit 