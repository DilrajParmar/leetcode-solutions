class Solution(object):
    def twoSum(self, nums, target):
        solution=[]
        seen={}
        for i in range(len(nums)):
            second_number=target-nums[i]
            if second_number in seen:
                if i!=seen[second_number]:
                    solution.append(i)
                    solution.append(index_second_num)
                    return solution
            else:
                try:
                    index_second_num=nums.index(second_number)
                    if i!=index_second_num:
                        solution.append(i)
                        solution.append(index_second_num)
                        return solution
                except ValueError:
                    continue
            seen[nums[i]]=i
            