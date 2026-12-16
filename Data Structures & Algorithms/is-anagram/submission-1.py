from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = defaultdict(int)

        if len(s) != len(t):
            return False

        for i in s:
            a[i] += 1
        
        for i in t:
            a[i] -= 1
            if a[i] < 0:
                return False
        
        return True