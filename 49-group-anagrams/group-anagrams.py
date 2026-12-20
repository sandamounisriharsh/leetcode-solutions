class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        f = {}
        for i in strs:
            if str(sorted(i)) in f:
                f[str(sorted(i))].append(i)
            else:
                f[str(sorted(i))] = [i]
        
        result = [i for i in f.values()]
        return result