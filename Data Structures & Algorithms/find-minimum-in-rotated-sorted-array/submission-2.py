class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                # Minimum must be to the right of mid.
                # mid itself cannot be the minimum.
                left = mid + 1
            else:
                # Minimum is at mid or to the left of mid.
                # Keep mid because it could be the minimum.
                right = mid

        return nums[left]
