class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        if len(nums) < 2 :
            return nums
        
        res = []
        product = 1
        zeros = 0
        zero_pos = 0
        for i, num in enumerate(nums):
            if num == 0 and zeros == 0:
                zeros +=1
                zero_pos = i
            elif num == 0:
                zeros +=1
            elif num != 0:
                product *= num

        if zeros > 1 :
            return [0] * len(nums)  

        if zeros > 0 :
            res = [0] * len(nums) 
            res[zero_pos] = product  
            return res 

        res.append(int(product / nums[0]))
        for i in range (1, len(nums)):
            prod = 0
            if nums[i] != 0: 
                prod = int(res[i - 1] * nums[i - 1] / nums[i])
            res.append(prod)

        return res
