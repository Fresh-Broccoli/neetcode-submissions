class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # key = difference, val = index of target - difference
        diff_dict = {}
        for i in range(len(nums)):
            current = nums[i]
            
            # Check if current value is in the dictionary
            if current in diff_dict:
                return [diff_dict[current], i]
            
            # If current is not in the diff dictionary,
            # Update the diff dictionary
            diff = target - current
            diff_dict[diff] = i
        raise Exception("Value not found error")
    