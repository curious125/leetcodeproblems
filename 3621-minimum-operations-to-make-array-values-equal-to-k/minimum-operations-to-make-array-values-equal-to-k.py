class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        for i in range(len(nums)):
            if nums[i] < k:
                return -1
        if k in nums:
            count = 0
        else: count = 1
        de = sorted(set(nums))
        count += len(de)
        return count - 1