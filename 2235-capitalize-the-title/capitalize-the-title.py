class Solution:
    def capitalizeTitle(self, title: str) -> str:
        a=title.split()
        ans=[]
        for i in range(len(a)):
            if len(a[i])>2:
                ans.append(a[i].capitalize())
            else:
                ans.append(a[i].lower())

        return " ".join(ans)