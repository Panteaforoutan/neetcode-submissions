class Solution:
    def countSubstrings(self, s: str) -> int:
        def expand (l, r, s_len):
            found = 0 
            while l >= 0 and r < s_len and s[l] == s[r]:
                    found += 1
                    l -= 1
                    r += 1
            return found
        
        count = 0
        s_len = len(s)
        for m in range(s_len):
            count += expand(m, m , s_len)
            count += expand(m , m + 1 , s_len)
        return count