class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        answer = 0

        for i in range(n):
            maxi = nums[i]
            mini = nums[i]

            for j in range(i, n):
                maxi = max(maxi, nums[j])
                mini = min(mini, nums[j])

                answer += maxi - mini

        return answer
        