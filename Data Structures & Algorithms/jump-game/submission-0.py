class Solution:
    def canJump(self, nums: List[int]) -> bool:
        current_location = len(nums) - 1
        target_location = len(nums) - 1
        while current_location -1 >= 0:
            current_location -= 1
            if nums[current_location] >= target_location - current_location:
                target_location = current_location
        return target_location == 0