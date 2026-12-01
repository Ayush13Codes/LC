class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # T: O(m * n), S: O(m * n)
        res = defaultdict(list) # charCount -> list of anagrams

        for s in strs:
            count = [0] * 26 # a....z

            for c in s:
                count[ord(c) - ord("a")] += 1 # a -> 0, z -> 25
            
            res[tuple(count)].append(s)

        return list(res.values())
        