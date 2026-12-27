class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if len(nums) == 0:
            return 0
        nums.sort()
        longest = 1
        longests = []
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1] + 1:
                longest += 1
            elif nums[i] >= nums[i-1] + 2:
                longests.append(longest)
                longest = 1
        longests.append(longest)
        return max(longests)