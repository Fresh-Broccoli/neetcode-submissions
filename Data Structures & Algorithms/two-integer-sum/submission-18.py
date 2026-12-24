class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff_dict = {}
        for i in range(len(nums)):
            current = nums[i]
            if current in diff_dict:
                return [diff_dict[current], i]
            diff_dict[target-current] = i
        raise Exception("No such answer exists")