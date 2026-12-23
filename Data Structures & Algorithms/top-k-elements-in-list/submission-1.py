class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {} # int -> frequency 
        for num in nums:
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1

        # sort int -> frequency by frequency - descending 
        return sorted(seen, key=seen.get, reverse=True)[:k]

        

        
        
