class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # we need to build a frequency map of each string
        # we then need to compare the frequency maps to see if the same letters appear with the same count 
        # note order does not matter!
        # O(n) time & space 
        sMap , tMap = {}, {}
        for cc in s:
            sMap[cc] = sMap.get(cc, 0) + 1
        for tt in t:
            tMap[tt] = tMap.get(tt,0) + 1
        
        for key, count in sMap.items():
            if tMap.get(key,0) != count:
                return False
        for key, count in tMap.items():
            if sMap.get(key,0) != count:
                return False
        return True