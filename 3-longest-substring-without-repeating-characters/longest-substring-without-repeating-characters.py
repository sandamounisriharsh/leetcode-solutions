class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st = ""
        count = 0
        for i in s:
            while i in st:
                st = st[1:]
            st+=i
            count = max(count,len(st))

        return count