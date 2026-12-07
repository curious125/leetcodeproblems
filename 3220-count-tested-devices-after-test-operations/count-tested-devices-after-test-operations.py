class Solution:
    def countTestedDevices(self, nums: List[int]) -> int:
        n = len(nums)
        count = 0
        for i in range(n):
            if nums[i] > 0:
                count += 1
                for j in range(i+1,n):
                    nums[j] = max(0,nums[j]-1)
        return count