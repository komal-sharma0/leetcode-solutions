# Contains Duplicate (LeetCode 217)

# Approach 1: Loop with a set
# Time: O(n) 20ms, Space: O(n) 33.25MB
# Idea: if a number is already in the set, it is a duplicate. Stops at the first repeat.
class Solution:
    def containsDuplicate(self, nums:list[int])->bool:
        set1 = set()
        for num in nums:
            if num in set1:
                return True
            set1.add(num)
        return False

# Approach 2: Compare set length with list length
# Time: O(n) 13ms, Space: O(n) 33.04MB
# Idea: a set removes repeats, so a shorter set means the list had a duplicate.
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        set1=set(nums)
        if len(set1)!=len(nums):
            return True
        else:
            return False
