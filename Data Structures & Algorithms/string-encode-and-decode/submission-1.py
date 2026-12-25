class Solution:

    def encode(self, strs: List[str]) -> str:
        
        divider = "ã"
        res = ""
        for s in strs:
            res += s + divider
        return res

        
    def decode(self, s: str) -> List[str]:
        divider = "ã"
        return s.split("ã")[:-1]

