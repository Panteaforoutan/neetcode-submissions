class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_lower = s.lower()
        s_clear = "".join(c for c in s_lower if c.isalnum())
        s_len = len(s_clear)
        for i in range(s_len - 1, 0, -1):
            if s_clear[i] != s_clear[s_len-i-1]:
                return False 
        return True