class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()

        if nums[0] != 0:
            return 0
      
        for i in range(1,len(nums)):
            if abs(nums[i] - nums[i-1]) == 2:
                return nums[i] - 1 
        return nums[-1] + 1