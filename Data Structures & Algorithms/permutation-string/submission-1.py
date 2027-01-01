class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False 
        
        s1_freqs = {}
        for s in s1:
            s1_freqs[s] = s1_freqs.get(s, 0) + 1

        # print(s1_freqs)

        l = 0
        s2_freqs = {}
        for r in range(len(s2)):
            s2_freqs[s2[r]] = s2_freqs.get(s2[r], 0) + 1
            # print(s2_freqs)
            
            if s1_freqs == s2_freqs:
                return True

            if r - l + 1 >= len(s1):
                if s2_freqs[s2[l]] == 1:
                    del s2_freqs[s2[l]]
                else:
                    s2_freqs[s2[l]] -= 1
                l += 1

        return False