class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        # This solution doesn't handle cases where left = mid
        # See these examples:
        # [0, 1]
        # [1, 0]
        while left < right:
            mid = (left + right)//2
            #print("left:", left)
            #print("right:", right)
            #print("mid:", mid)
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
            
        return nums[(left + right)//2]