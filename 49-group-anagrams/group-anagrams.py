class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        f = defaultdict(list)
        for i in strs:
            key = "".join(sorted(i))
            f[key].append(i)
        return list(f.values())
