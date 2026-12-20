class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d = defaultdict(int)
        result =[]
        if len(nums)<=1:
            return nums
        for i in nums:
            d[i] += 1
        d = dict(sorted(d.items(), key=lambda item:item[1], reverse =True))
        for i in d:
            result.append(i)
            if len(result) == k:
                return result
