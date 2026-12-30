class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) < 2 :
            return 0
        new_min = prices[0]
        new_max = prices[1]
        best_prof = 0
        day_buy, day_sell = 0, 0
        i = 0
        while i < (len(prices)):
            if prices[i] <= new_min: # found a new min 
                best_prof = max(new_max - new_min, best_prof)
                new_min = prices[i]
                day_buy = i
                new_max = prices[i+1] if i+1 < len(prices) else new_max
                day_sell = i+1 if i+1 < len(prices) else day_sell
                i += 1
            else: # greater than min
                while i < len(prices) and prices[i] > new_min:
                    if new_max < prices[i]:
                        new_max = prices[i]
                        day_sell = i
                    i += 1
        return max(new_max - new_min, best_prof) if day_buy < day_sell else best_prof