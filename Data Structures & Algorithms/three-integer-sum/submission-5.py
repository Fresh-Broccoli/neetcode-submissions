class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        # Sort nums: O(nlogn)
        sorted_nums = sorted(nums)

        # Duplicate Tracker set
        # Stores string representation of potential triplets
        duplicate_tracker = set()

        # Output
        output = []

        # Iterate through sorted_nums, for each iteration,
        # use two-pointers to find possible solutions
        for i in range(len(sorted_nums)-2): # Step i at the third last spot because we'll need
            # to consider j and k

            temp_target = sorted_nums[i]
            j, k = i+1, len(sorted_nums)-1

            while j < k:
                s = sorted_nums[i] + sorted_nums[j] + sorted_nums[k]

                if s == 0:
                    # Need a way to check for duplicate entries
                    # Also need to think about how to update two-pointers.
                    
                    # Deal with duplicates:
                    pa = [sorted_nums[i], sorted_nums[j], sorted_nums[k]]
                    # Will need separator to deal with multi-digit answers
                    sr = "-".join([str(c) for c in pa])
                    if sr not in duplicate_tracker:
                        # If string representation of the potential answer is
                        # already in the set, we just pass. Otherwise, append
                        # to output
                        output.append(pa)
                    duplicate_tracker.add(sr)
                    j += 1

                elif s > 0:
                    # If sum is greater than 0, we need to make sorted_nums[k]
                    # smaller. Hence, shrink k by 1
                    k -= 1
                else:
                    # If sum is less than 0, we need to make sorted_nums[j]
                    # bigger. Hence, increment j by 1
                    j += 1
        print("Duplicate:", duplicate_tracker)
        return output