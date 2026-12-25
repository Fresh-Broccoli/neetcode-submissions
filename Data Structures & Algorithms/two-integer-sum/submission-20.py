class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # key = number in nums, val = index
        # nums = [4,5,6] target = 10
        diff_dict = {}
        for i in range(len(nums)):
            if nums[i] in diff_dict:
                return [diff_dict[nums[i]], i]
            diff = target - nums[i]
            diff_dict[diff] = i

            