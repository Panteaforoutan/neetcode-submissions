class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        left = 0 
        max_count = 0
        longest = 0

        for right in range(len(s)):
            counts[s[right]] = counts.get(s[right], 0) + 1
            max_count = max(max_count, counts[s[right]])

            if (right - left + 1) - max_count > k: # no more replacements
                counts[s[left]] -= 1
                left += 1
            
            longest = max(longest, right - left + 1)

        return longest