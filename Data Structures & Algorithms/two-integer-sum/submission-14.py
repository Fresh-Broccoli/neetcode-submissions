class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff_dict = {} # key = diff, val = [indices]
        for i in range(len(nums)):
            diff = target - nums[i]
            if nums[i] in diff_dict:
                return [diff_dict[nums[i]][0], i]
            if diff in diff_dict:
                diff_dict[diff].append(i)
            else:
                diff_dict[diff] = [i]