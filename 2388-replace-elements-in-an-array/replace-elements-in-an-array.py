      
class Solution(object):
    def arrayChange(self, nums, operations):

        position = {}

        for i in range(len(nums)):
            position[nums[i]] = i

        for old, new in operations:

            index = position[old]

            nums[index] = new

            position[new] = index

            del position[old]

        return nums

        