class Solution:
    def sortSentence(self, s: str) -> str:
        arr=[]
        for x in s.split():
            arr.append(x[::-1])
        arr.sort()    
        ans=''
        for x in arr:
            ans+= x[::-1][:-1]
            ans+=' '
        return(ans.strip())           