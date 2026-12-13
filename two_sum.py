# Two Sum (LeetCode 1)

# Approach 1: Brute force
# Time: O(n^2), Space: O(1)
# Idea: check every pair of numbers
class Solution:
    def twoSum(self, nums:List[int], target:int)-> List[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]


# Approach 2: Hash map
# Time: O(n), Space: O(n)
# Idea: for each number, check if its partner (target - number) was already seen
class Solution:
    def twoSum(self, nums:List[int], target:int)-> List[int]:
        seen = {}
        for i in range(len(nums)):
            partner = target - nums[i]
            if partner in seen:
                return [seen[partner], i]
            seen[nums[i]] = i
