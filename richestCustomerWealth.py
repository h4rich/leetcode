
# 1672. Richest Customer Wealth


class Solution(object):
    def maximumWealth(self, accounts):
        max_wealth = 0

        for customer in accounts:
            total = sum(customer)
            max_wealth = max(max_wealth, total) 

        return max_wealth        
              