class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        
        r = list(s)
        for i in range(0, len(r), 2 * k):
            r[i : i + k] = reversed(r[i : i + k])

        return "".join(r) 