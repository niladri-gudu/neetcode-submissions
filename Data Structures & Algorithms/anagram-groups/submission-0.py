from collections import defaultdict

class Solution:
    def groupAnagrams(self, strings: List[str]) -> List[List[str]]:
        final = defaultdict(list)

        for string in strings:
            temp = defaultdict(int)
            for ch in string:
                temp[ch] += 1

            key = tuple(sorted(temp.items()))
            final[key].append(string)
        
        return list(final.values())