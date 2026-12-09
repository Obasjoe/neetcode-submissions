class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        seen = {}

        for char in s:
            if char in seen:
                seen[char] += 1
            else:
                seen[char] = 1

        for character in t:
            if character in seen:
                seen[character] -= 1
                if seen[character] == 0:
                    seen.pop(character)
            else:
                return False

        if len(seen) == 0:
            return True

        else:
            return False
        