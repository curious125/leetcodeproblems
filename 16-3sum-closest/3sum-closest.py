class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        n = len(nums)
        c = nums[0] + nums[1] + nums[2]
        for i in range(n-2):
            l = i + 1
            r = n - 1
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if abs(total - target) < abs(c - target):
                    c = total
                if total < target:
                    l += 1
                elif total > target:
                    r -= 1
                else:
                    return total
        return c
        