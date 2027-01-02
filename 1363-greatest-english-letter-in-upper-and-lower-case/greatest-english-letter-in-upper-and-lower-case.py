class Solution:
    def greatestLetter(self, s: str) -> str:
        l = []
        u = []
        
        for letters in range(len(s)):
            if s[letters].islower():
                l.append(s[letters])
            if s[letters].isupper():
                u.append(s[letters])
                
        lower = "".join(list(dict.fromkeys(l)))
        upper = "".join(list(dict.fromkeys(u)))
        
        greatest = ""
        for char in lower:
            if char.upper() in upper:
              
                if char.upper() > greatest:
                    greatest = char.upper()
                    
        return greatest
