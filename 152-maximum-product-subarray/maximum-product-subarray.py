class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max = float('-inf')
        n = len(nums)
        s = []
        for i in range(n):
            curr = 1
            for j in range(i,n):
                curr *= nums[j]
                if curr > max:
                    max = curr
        return max