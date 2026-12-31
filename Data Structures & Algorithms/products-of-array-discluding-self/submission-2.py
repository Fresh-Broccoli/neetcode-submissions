class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1,  2,  4,  6]
        # [1,  1,  2,  8]
        # [48, 24, 6, 1]
        # [1,  6,  24, 48]
        left_to_right, right_to_left = [1], [1]
        
        for i in range(1,len(nums)):
            left_to_right.append(nums[i-1]*left_to_right[i-1])
            right_to_left.append(nums[len(nums)-i]*right_to_left[i-1])
        
        output = []
        for i in range(len(nums)):
            output.append(left_to_right[i]*right_to_left[len(nums)-i-1])
        return output