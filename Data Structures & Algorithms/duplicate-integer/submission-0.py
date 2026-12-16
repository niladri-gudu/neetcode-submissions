from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        temp = defaultdict(int)

        for i in nums:
            if i in temp:
                return True
            else:
                temp[i] += 1
        
        return False