class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        s = []
        p = []
        product = 1
        for i in range(len(nums)):
            s.append(product)
            product = product*nums[i]

        product = 1
        for i in range(len(nums)-1,-1,-1):
            p.append(product)
            product = product*nums[i]
        p = p[::-1]

        result = [i*j for i,j in zip(s,p)]
        return result