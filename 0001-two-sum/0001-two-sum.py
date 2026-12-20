class Solution(object):
    def twoSum(self, nums, target):
        solution=[]
        seen={}
        for i in range(len(nums)):
            second_number=target-nums[i]
            if second_number in seen:
                if i!=seen[second_number]:
                    solution.append(i)
                    solution.append(seen[second_number])
                    return solution
            seen[nums[i]]=i
            