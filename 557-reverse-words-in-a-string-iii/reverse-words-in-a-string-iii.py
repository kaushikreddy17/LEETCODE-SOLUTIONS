class Solution:
    def reverseWords(self, s: str) -> str:
        r=s.split()
        ans=[]
        for letters in range(len(r)):
            ans.append(r[letters][::-1])
        return " ".join(ans)
 