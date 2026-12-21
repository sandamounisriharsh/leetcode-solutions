class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        my_map = {0: 1}
        total_sum = 0 
        ans = 0 

        for num in nums :
            total_sum += num 
            ans += my_map.get(total_sum -k , 0)
            my_map[total_sum] = my_map.get(total_sum, 0) +1
        return ans 

