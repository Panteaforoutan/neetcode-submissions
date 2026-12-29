class Solution:
    def countSubstrings(self, s: str) -> int:
        
        m = 0
        count = len(s)
        s_len = len(s)
        while m < s_len:
            l = m - 1 
            r = m + 1
            while l >= 0 and r < s_len:
                if s[l] == s[r]:
                    l -= 1
                    r += 1
                    count += 1
                else: 
                    break
            l = m 
            r = m + 1      
            while l >= 0 and r < s_len:  
                if s[l] == s[r]:
                    count += 1 
                    l -= 1
                    r += 1
                else:
                     break
            m += 1
        return count