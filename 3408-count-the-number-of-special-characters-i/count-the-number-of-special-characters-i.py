class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        l=[]
        u=[]

        for letters in range(len(word)):
            if word[letters].islower():
                l.append(word[letters])
            if word[letters].isupper():
                u.append(word[letters])

        lower = "".join(list(dict.fromkeys(l)))
        upper = "".join(list(dict.fromkeys(u)))

        count = 0
        for char in lower:
            if char.upper() in upper:
                count += 1
                
        return count

