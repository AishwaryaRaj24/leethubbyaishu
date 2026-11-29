class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        result = []

        for u, v in requests:
            rootU = find(u)
            rootV = find(v)

            # Already in the same group
            if rootU == rootV:
                result.append(True)
                continue

            # Check all restrictions
            allowed = True

            for x, y in restrictions:
                rootX = find(x)
                rootY = find(y)

                if (rootU == rootX and rootV == rootY) or \
                   (rootU == rootY and rootV == rootX):
                    allowed = False
                    break

            if allowed:
                parent[rootU] = rootV
                result.append(True)
            else:
                result.append(False)

        return result