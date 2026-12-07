class Solution:
    def countTestedDevices(self, nums: List[int]) -> int:
        n = len(nums)
        count = 0
        for i in range(n):
            if nums[i] - count > 0:
                count += 1
        return count