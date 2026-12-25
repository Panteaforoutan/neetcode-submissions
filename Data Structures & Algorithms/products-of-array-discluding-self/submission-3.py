class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        if len(nums) < 2 :
            return nums
        
        res = []
        product, zeros, zero_pos = 1, 0 , 0


        for i, num in enumerate(nums):
            if num == 0 and zeros == 0:
                zeros +=1
                zero_pos = i
            elif num == 0:
                zeros +=1
            else:
                product *= num

        if zeros > 1 :
            return [0] * len(nums)  

        if zeros > 0 :
            res = [0] * len(nums) 
            res[zero_pos] = product  
            return res 

        return [product // n for n in nums]
