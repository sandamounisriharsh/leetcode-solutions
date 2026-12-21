class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d = {}
        d[0]=1
        cnt = 0
        sum = 0
        for i in nums:
            sum+=i
            n = sum-k
            cnt += d.get(n,0)
            d[sum]=d.get(sum,0)+1
        return cnt

