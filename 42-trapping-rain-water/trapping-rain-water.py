class Solution:
    def trap(self, height: list[int]) -> int:
        i,j=0,len(height)-1
        total = 0
        lmax,rmax = 0,0
        while i<j:
            if height[i]<height[j]:
                if lmax>height[i]:
                    total+=lmax-height[i]
                else:
                    lmax = height[i]
                i+=1

            else:
                if rmax>height[j]:
                    total+=rmax-height[j]
                else:
                    rmax = height[j]
                j-=1
        return total
                