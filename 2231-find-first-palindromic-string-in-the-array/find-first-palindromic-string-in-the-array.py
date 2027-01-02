class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        ans=[]
        for word in range(len(words)):
            if words[word]=="".join(reversed(words[word])):
                ans.append(words[word])
        
        if len(ans)==0:
            return ""
        else:
            return ans[0]
           
