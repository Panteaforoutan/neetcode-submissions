class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # sort each string 
        # perhaps use a dictionary? of lists
        # for each string in strs sortet()
        # dictionary sorted(str) -> the str
        # make a sublist of values
        
        anagrams = {}
        for st in strs:
            srtd_str = str(sorted(st))
            if srtd_str not in anagrams:
                anagrams[srtd_str] = [st]
            else: 
                anagrams[srtd_str].append(st)
        
        res = []
        for key in anagrams:
            res.append(anagrams[key])

        return res
