class Solution(object):
    def minDeletion(self, s, k):
        freq = {}

        # Count frequency
        for i in s:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1

        # Sort frequencies
        values = sorted(freq.values())

        # Number of distinct characters to remove
        remove = len(freq) - k

        ans = 0

        # Delete characters with minimum frequencies
        for i in range(remove):
            ans += values[i]

        return ans