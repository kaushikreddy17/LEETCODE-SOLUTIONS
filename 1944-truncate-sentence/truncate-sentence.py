class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        ans=[]
        r=s.split()
        for words in range(k):
            ans.append(r[words])
        return " ".join(ans)
