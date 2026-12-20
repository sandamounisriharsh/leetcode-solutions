class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        count = 1
        max_count = 1
        setn = set(nums)
        for i in setn:
            if i-1 not in setn:
                count =1
                while i+count in setn:
                    count +=1
                max_count = max(max_count,count)
        return max_count