class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        counts = {}

        for string in s:
            if string not in counts:
                counts[string] = 1
            else:
                counts[string] += 1

        for string in t:
            if string not in counts:
                return False
            else:
                counts[string] -= 1

        return all(val == 0 for val in counts.values()) and len(s) == len(t)