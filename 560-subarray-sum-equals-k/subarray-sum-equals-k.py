class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d = defaultdict(int)
        d[0]=1
        cnt = 0
        sum = 0
        for i in nums:
            sum+=i
            n = sum-k
            cnt += d[n]
            d[sum]+=1
        return cnt

