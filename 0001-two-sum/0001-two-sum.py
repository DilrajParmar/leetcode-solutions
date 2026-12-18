class Solution(object):
    def twoSum(self, nums, target):
        count=-1
        solution=[]
        for i in nums:
            count+=1
            count_2=count+1
            for i in range (count+1,len(nums)):
                if int(nums[count])+int(nums[count_2])==target:
                    solution.append(count)
                    solution.append(count_2)
                    return solution
                else:
                    count_2+=1