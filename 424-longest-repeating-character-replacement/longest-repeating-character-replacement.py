class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxf = lent = i = 0
        st = [0] * 26

        for j in range(len(s)):
            st[ord(s[j]) - ord("A")] += 1
            maxf = max(maxf, st[ord(s[j]) - ord("A")])

            while (j - i + 1) - maxf > k:
                st[ord(s[i]) - ord("A")] -= 1
                i += 1

            lent = max(lent, j - i + 1)

        return lent
