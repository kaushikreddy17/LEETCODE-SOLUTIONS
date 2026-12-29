class Solution:
    def similarPairs(self, w: List[str]) -> int:
        cnt=0
        for i in range(len(w)):
            for j in range(i):
                
                if set(w[i])==set(w[j]):
                    cnt+=1
        return cnt
        