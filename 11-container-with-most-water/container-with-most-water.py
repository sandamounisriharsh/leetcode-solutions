class Solution:
    def maxArea(self, height: list[int]) -> int:
        i,j=0,len(height)-1
        maz = 0
        while i != j:
            w = j-i
            l = min(height[i],height[j])
            area = w*l
            maz = max(maz,area)
            if height[i]<height[j]:
                i+=1
            else:
                j-=1
        return maz
