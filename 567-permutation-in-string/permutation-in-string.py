class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        arr1 = [0]*26
        arr2 = [0]*26
        i=0
        for j in s1:
            arr1[ord(j)-ord('a')]+=1
        for j in range(len(s2)):
            arr2[ord(s2[j])-ord('a')]+=1
            
            if j-i+1 > len(s1):
                arr2[ord(s2[i])-ord('a')]-=1
                i+=1
            if j-i+1== len(s1):
                if(arr1==arr2):
                    return True
        return False