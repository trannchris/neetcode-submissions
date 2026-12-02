class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictS = {}                                  
        dictT = {}
        if len(s) != len(t):
            return False
        
        for i in range(len(s)):
            dictS[s[i]] = dictS.get(s[i], 0) + 1
            dictT[t[i]] = dictT.get(t[i], 0) + 1
        
        for i in range(len(s)):
            if dictS[s[i]] != dictT.get(s[i], 0):
                return False

        return True
        