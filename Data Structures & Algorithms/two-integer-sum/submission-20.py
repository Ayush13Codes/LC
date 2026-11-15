class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # T: O(n), S: O(n)
        num_index = {} # num -> index

        for i, n in enumerate(nums):
            diff = target - n
            if diff in num_index:
                return [num_index[diff], i]
            num_index[n] = i
        
        return -1