class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        l = 0
        while l < len(nums) - 2:
            if l > 0 and nums[l] == nums[l - 1]:          # NEW
                l += 1
                continue
            m = l + 1
            r = len(nums) - 1
            while m < r:
                total = nums[l] + nums[m] + nums[r]
                if total > 0:
                    r -= 1
                elif total < 0:
                    m += 1
                else:
                    res.append([nums[l], nums[m], nums[r]])
                    m += 1
                    r -= 1
                    while m < r and nums[m] == nums[m - 1]:   # NEW
                        m += 1
            l += 1
        return res