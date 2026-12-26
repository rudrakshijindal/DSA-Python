class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)
        a = n // 2
        count = 1

        for i in range(len(nums)-1):
            if nums[i+1] == nums[i]:
                count = count + 1
            else:
                count = 1

            if count > a:
                return nums[i+1]

        return nums[0]
