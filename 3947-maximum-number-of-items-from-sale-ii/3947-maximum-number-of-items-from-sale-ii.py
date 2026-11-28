class Solution(object):
    def maximumSaleItems(self, items, budget):
        """
        :type items: List[List[int]]
        :type budget: int
        :rtype: int
        """
        n = len(items)

        # Find the cheapest price and maximum factor
        minPrice = min(price for factor, price in items)
        maxFactor = n
        freq = [0] * (maxFactor + 1)
        for factor, price in items:
            freq[factor] += 1
        bonus = [0] * (maxFactor + 1)
        for factor in range(1, maxFactor + 1):
            count = 0
            for multiple in range(factor, maxFactor + 1, factor):
                count += freq[multiple]
            bonus[factor] = count - 1
        deals = []
        for factor, price in items:
            freeCount = bonus[factor]
            if freeCount > 0 and price < 2 * minPrice:
                deals.append((price, freeCount))
        deals.sort()
        total = 0
        for price, capacity in deals:
            if budget < price:
                break
            take = min(capacity, budget // price)
            total += 2 * take
            budget -= price * take
        total += budget // minPrice
        return total