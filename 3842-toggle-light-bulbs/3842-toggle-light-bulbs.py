class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        ans = {}
        for i in bulbs:
            if i not in ans:
                ans[i] = 1 
            else:
                ans[i] += 1 
        ok = []
        for key,values in ans.items():
            if values % 2 == 1:
                ok.append(key)
        a = ok.sort()
        return ok
            