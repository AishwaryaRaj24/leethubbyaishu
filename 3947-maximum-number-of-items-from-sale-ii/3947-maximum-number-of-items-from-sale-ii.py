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

        # Count frequency of each factor
        freq = [0] * (maxFactor + 1)

        for factor, price in items:
            freq[factor] += 1

        # Count divisible item types for each factor
        bonus = [0] * (maxFactor + 1)

        for factor in range(1, maxFactor + 1):
            count = 0

            for multiple in range(factor, maxFactor + 1, factor):
                count += freq[multiple]

            bonus[factor] = count - 1

        # Collect profitable purchases
        deals = []

        for factor, price in items:
            freeCount = bonus[factor]

            # Each purchase can give one free item.
            # A deal costs price and yields 2 copies.
            if freeCount > 0 and price < 2 * minPrice:
                deals.append((price, freeCount))

        # Cheapest deals first
        deals.sort()

        total = 0

        # Spend budget on deals
        for price, capacity in deals:
            if budget < price:
                break

            take = min(capacity, budget // price)

            total += 2 * take
            budget -= price * take

        # Spend remaining budget on cheapest regular items
        total += budget // minPrice

        return total