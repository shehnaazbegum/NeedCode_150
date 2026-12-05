class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_p =0
        small=prices[0]
        for i in prices:
            if i<small:
                small=i
            profit=i-small
            if profit > max_p:
                max_p=profit
        return max_p
