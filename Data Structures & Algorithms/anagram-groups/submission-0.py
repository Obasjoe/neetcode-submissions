class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        
        for word in strs:
            # print(word)
            # sorted(word)
            sorted_word = ''.join(sorted(word))
            # print(sorted_word)
            if sorted_word not in seen:
                seen[sorted_word] = []
            seen[sorted_word].append(word)
            # print(seen)

        return list(seen.values())