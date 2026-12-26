from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        max_count = 0
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
            if counts[num] > max_count:
                max_count = counts[num]

        # Index `count - 1` stores all numbers with frequency `count`
        bucket: List[List[int] | None] = [None] * max_count
        for num, count in counts.items():
            if bucket[count - 1] is None:
                bucket[count - 1] = [num]
            else:
                bucket[count - 1].append(num)

        output = []
        for i in range(len(bucket) - 1, -1, -1):
            if bucket[i] is not None:
                output.extend(bucket[i])
                if len(output) >= k:
                    break

        return output[:k]
