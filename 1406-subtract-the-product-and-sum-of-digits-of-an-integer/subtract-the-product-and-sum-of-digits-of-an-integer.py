class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        s=0
        p=1
        
        while n>0:
            r=n%10
            p=p*r
            s=s+r
            n=n//10

        return p-s 