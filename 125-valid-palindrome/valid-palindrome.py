class Solution:
    def isPalindrome(self, s: str) -> bool:
        c=("".join(x for x in s if x not in string.punctuation)).replace(" ","").lower()

        return c[::-1]==c