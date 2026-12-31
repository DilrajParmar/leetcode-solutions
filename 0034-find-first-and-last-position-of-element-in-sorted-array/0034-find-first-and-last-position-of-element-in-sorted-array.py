class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        left=0
        right=len(nums)
        while left<right:
            middle=(left+right)//2
            if nums[middle]<target:
                left=middle+1
            else:
                right=middle
        start_pos=left
        if start_pos==len(nums) or nums[start_pos]!=target:
            return [-1,-1]
        right=len(nums)
        while left<right:
            middle=(left+right)//2
            if nums[middle]<=target:
                left=middle+1
            elif nums[middle]>target:
                right=middle
        end_pos=left-1
        return [start_pos,end_pos]





