class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0 
        r = 0
        subs = dict()
        longest = 0
        for r, ch in enumerate(s):
            if ch in subs and subs[ch] >= l:
                l = subs[ch] + 1 
            subs[ch] = r
            longest = max(longest, r - l + 1)
        return longest