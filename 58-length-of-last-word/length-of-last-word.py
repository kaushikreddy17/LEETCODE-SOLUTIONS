class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s.strip()
        r=s.split()
        for i in range(len(r)):
            if i==len(r)-1:
                l=len(r[i])
        return l