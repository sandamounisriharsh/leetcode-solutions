class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st = []
        c =0
        cmax=0
        for i in s:
            while i in st:
                st.pop(0)
            st.append(i)
 
            c=len(st)
            cmax = max(c,cmax)
        return cmax