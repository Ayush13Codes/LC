class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # T: O(m * n), S: O(m * n)
        res = defaultdict(list) # char count -> list of anagrams

        for s in strs:
            count = [0] * 26 # a...z

            for c in s:
                idx = ord(c) - ord("a")
                count[idx] += 1
            
            res[tuple(count)].append(s)

        return list(res.values())