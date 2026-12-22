class Solution:
    def longestPalindrome(self, s: str) -> str:
        def manacher_radius(s):
            t = "^#" + "#".join(s) + "#$"
            N = len(t)
            p = [0] * N
            center, right = 0, 0
            for i in range(1, N - 1):
                mirror = 2 * center - i
                if i < right:
                    p[i] = min(right - i, p[mirror])
                while t[i - p[i] - 1] == t[i + p[i] + 1]:
                    p[i] += 1
                if p[i] + i > right:
                    center = i
                    right = p[i] + i
            return p

        if not s:
            return ""
        p = manacher_radius(s)
        l, r = 0, 0
        N = len(p)
        for i in range(1, N - 1):
            if p[i] > r:
                r = p[i]
                l = i
        start = (l - r) // 2
        end = (l + r) // 2
        return s[start:end]