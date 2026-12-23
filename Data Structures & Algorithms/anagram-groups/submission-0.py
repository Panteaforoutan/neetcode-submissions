class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # sort each string 
        # perhaps use a dictionary? of lists
        # for each string in strs sortet()
        # dictionary sorted(str) -> the str
        # make a sublist of values
        
        anagrams = {}
        for st in strs:
            if str(sorted(st)) not in anagrams:
                anagrams[str(sorted(st))] = [st]
            else: 
                anagrams[str(sorted(st))].append(st)
        
        res = []
        for key in anagrams:
            res.append(anagrams[key])

        return res
