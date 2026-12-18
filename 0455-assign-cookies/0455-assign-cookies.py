class Solution(object):
    def findContentChildren(self, g, s):
        """
        :type g: List[int]
        :type s: List[int]
        :rtype: int
        """
        g.sort()
        s.sort()

        l = 0 #g
        r = 0 #s

        n = len(g)
        m = len(s)

        while l < n and r < m:
            if s[r] >= g[l]:
                l += 1 
            r += 1 
        return l