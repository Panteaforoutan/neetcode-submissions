class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {} # int -> frequency 
        for num in nums:
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1
        
        # seen = {7: 2}

        # sort int -> frequency by frequency - descending 
        sortedS = dict(sorted(seen.items(), key=lambda item: item[1], reverse=True))

        res = []
        for key in sortedS:
            res.append(key)
            if len(res) == k:
                return res

        
        
