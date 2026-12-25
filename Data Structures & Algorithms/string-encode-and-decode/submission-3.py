class Solution:
    DIVIDER = chr(256)
    def encode(self, strs: List[str]) -> str:
        
        return "".join(s + self.DIVIDER for s in strs)


        
    def decode(self, s: str) -> List[str]:
        
        return s.split(self.DIVIDER)[:-1]

