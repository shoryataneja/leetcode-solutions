class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        p = ""
        for i in s:
            if i.isalnum():
                p += i.lower()
        
        left = 0 
        right = len(p) - 1 

        while (left < len(p)):
            if p[left] != p[right]:
                return False 
            left += 1 
            right -= 1 
        return True
        