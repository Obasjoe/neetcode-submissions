class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) > len(t) or len(t) > len(s):
            return False
        
        seen = {}

        for char in s:

            if char in seen:

                seen[char] += 1

            else:
                seen[char] = 1

        for char in t:

            if char in seen:

                seen[char] -= 1

                if seen[char] == 0:
                    seen.pop(char)

            else:
                return False
        if len(seen) == 0:
            return True
        