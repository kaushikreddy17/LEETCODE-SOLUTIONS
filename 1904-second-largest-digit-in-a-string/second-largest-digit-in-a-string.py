class Solution:
    def secondHighest(self, s: str) -> int:
        r = list(s)
        ans = []
        for letters in range(len(r)):
            if r[letters].isnumeric():
                ans.append(int(r[letters])) 
                
        ans.sort(reverse=True)              
        
        for i in range(len(ans) - 1):       
            if ans[i] > ans[i+1]:           
                return ans[i+1]             
                
        return -1                           
