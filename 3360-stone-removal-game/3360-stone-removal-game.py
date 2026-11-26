class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        def solve(stones,remove ):
            if stones<remove:
                return False
            return not solve(stones-remove,remove-1)
        return solve(n,10)