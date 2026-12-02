class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs: return "//"
        if len(strs) == 1: return strs[0] + "\t"

        return '\m'.join(strs) if len(strs) > 1 else strs[0]

    def decode(self, s: str) -> List[str]:
        if s == "//": return []
        if s.endswith("\t"): return [s.replace('\t', '')]

        return s.split("\m")
