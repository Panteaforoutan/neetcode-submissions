class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for st in strs:
            sortedS = str(sorted(st))
            res[sortedS].append(st)

        return list(res.values())
