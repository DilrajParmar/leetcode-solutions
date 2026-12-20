class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        if target in nums:
            return nums.index(target)
        elif target>max(nums):
            return len(nums)
        elif target<min(nums):
            return 0
        else:
            for i in range(len(nums)):
                if nums[i]<target and nums[i+1]>target:
                    return i+1
                