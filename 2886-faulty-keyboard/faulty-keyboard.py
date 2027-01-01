class Solution:
    def finalString(self, s: str) -> str:
        r=list(s)
        ans=[]
        for letters in range(len(r)):
            if r[letters]=="i":
                ans.reverse()
            else:
                ans.append(r[letters])

        return "".join(ans)