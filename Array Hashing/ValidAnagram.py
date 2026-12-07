class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        pres=[0]*26
        for j in s:
            pres[ord(j)-ord('a')] += 1
        for k in t:
            pres[ord(k)-ord('a')]-=1

        for l in pres:
            if l!=0:
                return False
        return True
