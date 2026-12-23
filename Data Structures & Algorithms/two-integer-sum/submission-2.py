class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if (len(nums) == 2):
            return [0,1]

        set_nums = set(nums)

        for i in range (len(nums)):
            target_num = target - nums[i]
            if target_num in set_nums and nums.index(target_num) != i: 
                if (i < nums.index(target_num)):
                    return [i, nums.index(target_num)]
                return [nums.index(target_num), i]
        
        
