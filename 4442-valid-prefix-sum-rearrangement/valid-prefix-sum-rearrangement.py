class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        nums.sort(reverse = True)
        if sum(nums) == k:
            return []
        s = 0
        for i in range(len(nums)-1):
            s += nums[i]
            if s == k:
                j = i + 1
                while j < len(nums) and nums[0] == nums[j]:
                    j += 1
                if j == len(nums):
                    return []
                nums[0],nums[j] = nums[j],nums[0]
                break
        return nums