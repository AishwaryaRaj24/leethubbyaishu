class Solution(object):
    def maximumSaleItems(self, items, budget):
        """
        :type items: List[List[int]]
        :type budget: int
        :rtype: int
        """
        n = len(items)
        bonus = [0] * n
        for i in range(n):
            for j in range(n):
                if i != j and items[j][0] % items[i][0] == 0:
                    bonus[i] += 1
        dp = [0] * (budget + 1)
        for i in range(n):
            price = items[i][1]
            free = bonus[i]
            newdp = dp[:]
            for b in range(price, budget + 1):
                newdp[b] = max(
                    newdp[b],
                    dp[b - price] + 1 + free
                )
                newdp[b] = max(
                    newdp[b],
                    newdp[b - price] + 1
                )
            dp = newdp
        return dp[budget]