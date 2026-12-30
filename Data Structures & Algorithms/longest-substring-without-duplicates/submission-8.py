class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0 
        r = 0
        subs = dict()
        longest = 0
        i = 0
        while i < len(s):
            ch = s[i]
            if ch in subs and subs[ch] >= l:
                longest = max(longest, r - l)
                l = subs[ch] + 1 
            subs[ch] = i
            r += 1
            i+=1
        return max(longest, r - l)