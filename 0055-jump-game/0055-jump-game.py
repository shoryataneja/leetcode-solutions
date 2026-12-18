class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        n = len(nums)
        maxidx = 0 
        for i in range(n):
            if i > maxidx:
                return False 
            maxidx = max(maxidx , i + nums[i])
        return True